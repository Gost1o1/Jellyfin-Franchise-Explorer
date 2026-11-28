"""Exercise Franchise Explorer's preference lifecycle with a simulated Jellyfin Web player."""
from pathlib import Path

from playwright.sync_api import sync_playwright


ROOT = Path(__file__).resolve().parents[1]
timeline = (ROOT / 'src/Jellyfin.Plugin.FranchiseExplorer/Web/franchise-timeline.js').read_text()
service = timeline.split('/* Franchise Explorer v0.8.9.5')[0]
contract = (ROOT / 'scripts/fixtures/jellyfin-web-subtitle-contract.js').read_text()

BOOT = r'''
const server='11111111-1111-4111-8111-111111111111', user='22222222-2222-4222-8222-222222222222';
const first='33333333-3333-4333-8333-333333333333', second='44444444-4444-4444-8444-444444444444';
const other='55555555-5555-4555-8555-555555555555';
const context={serverId:server,userId:user,deviceId:'web-device',token:'test-token',
  prefix:'/jellyfin',itemIds:[first,second]};
const commands=[];
let sessions=[], preference={hasPreference:true,subtitleEnabled:false,subtitleLanguage:''};
let holdEnrollment=false, releaseEnrollment=null;
const data={subtitleStreamIndex:-1,secondarySubtitleStreamIndex:-1};
const video=document.querySelector('video');
const tracks=new Map([[7,'eng'],[11,'deu'],[13,'fra']].map(([index,language])=>
  [index,video.addTextTrack('subtitles',language,language)]));
const streams=new Map([...tracks.keys()].map(index=>[index,{Index:index,DeliveryMethod:'External'}]));
const player={setSubtitleStreamIndex(index){
  for(const [stream,track] of tracks)track.mode=stream===index?'showing':'disabled';
}};
const self={_currentPlayer:player,getSubtitleStream:(_,index)=>streams.get(index),
  playMethod:()=> 'DirectPlay',trackHasSecondarySubtitleSupport:()=>true,
  setSecondarySubtitleStreamIndex(index){data.secondarySubtitleStreamIndex=index;}};
createJellyfinSubtitleContract({self,enableLocalPlaylistManagement:()=>true,
  getCurrentSubtitleStream:()=>streams.get(data.subtitleStreamIndex),
  changeStream:()=>{throw Error('External subtitles must not restart the video');},
  getCurrentTicks:()=>0,getPlayerData:()=>data});
function start(id, index) {
  player.setSubtitleStreamIndex(index);
  data.subtitleStreamIndex=index;
  sessions=[{Id:'actual-web-session',UserId:user,DeviceId:'web-device',NowPlayingItem:{Id:id},
    PlayState:{SubtitleStreamIndex:index}}];
}
function select(index) {
  self.setSubtitleStreamIndex(index);
  sessions[0].PlayState.SubtitleStreamIndex=data.subtitleStreamIndex;
}
function showing() {
  return [...tracks].filter(([,track])=>track.mode==='showing').map(([index])=>index);
}
function response(value){return new Response(JSON.stringify(value),{status:200,
  headers:{'Content-Type':'application/json'}});}
window.fetch=async (url,options={})=>{
  if(url.endsWith('/ViewerPreferences'))return response(preference);
  if(url.endsWith('/PlaybackPreferences')){
    const {enabled,language}=JSON.parse(options.body);
    if(holdEnrollment)await new Promise(resolve=>{
      releaseEnrollment=()=>{holdEnrollment=false;releaseEnrollment=null;resolve();};
    });
    return response({hasPreference:true,enabled,subtitleLanguage:language,
      subtitleStreamIndex:enabled?(language==='fra'?13:11):null,
      mediaSourceId:enabled?'source-a':null,deviceId:'web-device'});
  }
  if(url.endsWith('/Sessions'))return response(sessions);
  if(url.endsWith('/Command')){
    const command=JSON.parse(options.body);
    commands.push(Number(command.Arguments.Index));
    select(commands.at(-1));
    return new Response(null,{status:204});
  }
  throw Error('Unexpected API request '+url);
};
const nativeSetTimeout=window.setTimeout;
let monitor=null;
window.setTimeout=callback=>{monitor=callback;return 1;};
window.clearTimeout=()=>{monitor=null;};
async function poll(){
  if(!monitor)throw Error('Subtitle monitor was not scheduled');
  const callback=monitor;
  monitor=null;
  callback();
  for(let attempts=0;!monitor && attempts<50;attempts++)
    await new Promise(resolve=>nativeSetTimeout(resolve,0));
  if(!monitor)throw Error('Subtitle poll did not finish');
}
'''


def run():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True,
            executable_path='/usr/bin/chromium' if Path('/usr/bin/chromium').exists() else None,
            args=['--no-sandbox'])
        page = browser.new_page()
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.on('console', lambda message: errors.append(message.text) if message.type == 'error' else None)
        page.route('http://jellyfin.test/**',
                   lambda route: route.fulfill(content_type='text/html', body='<video></video>'))
        page.goto('http://jellyfin.test/web/index.html')
        page.add_script_tag(content=contract)
        page.add_script_tag(content=BOOT)
        page.add_script_tag(content=service)

        launch = page.evaluate('FranchiseSubtitlePreferences.prepare(context)')
        assert launch['subtitleStreamIndex'] is None and not launch['mediaSourceId']
        page.evaluate('''async () => {
          const remembered = restoreJellyfinRememberedSecondary({DefaultSubtitleStreamIndex:-1},
            {DefaultSecondarySubtitleStreamIndex:7});
          start(first,remembered.DefaultSubtitleStreamIndex);
          await poll();
        }''')
        assert page.evaluate('showing()') == [7], 'Disabled override must preserve Jellyfin defaults'
        page.evaluate('async () => {select(13);await poll();}')
        assert page.evaluate('showing()') == [13] and page.evaluate('commands') == []

        page.evaluate('''async () => {
          preference = {...preference,subtitleEnabled:true,subtitleLanguage:'deu'};
          await poll();
        }''')
        assert page.evaluate('showing()') == [11] and page.evaluate('commands') == [11]
        page.evaluate('async () => {select(-1);await poll();}')
        assert page.evaluate('showing()') == [], 'Manual Off must survive enabled override'
        page.evaluate('async () => {select(7);await poll();}')
        assert page.evaluate('showing()') == [7] and page.evaluate('commands') == [11]

        page.evaluate('''async () => {
          start(second,11);
          await poll();
          select(13);
          await poll();
          preference = {...preference,subtitleEnabled:false};
          await poll();
        }''')
        assert page.evaluate('showing()') == [13], 'A queue transition and disabled override must leave later manual choices intact'
        assert page.evaluate('commands') == [11]

        # An explicit live preference change may finish after another item has
        # replaced the one that was playing when the change began.
        page.evaluate('''() => {
          preference = {...preference,subtitleEnabled:true,subtitleLanguage:'fra'};
          holdEnrollment=true;
          window.pendingRefresh=FranchiseSubtitlePreferences.refresh();
        }''')
        page.wait_for_function('typeof releaseEnrollment === "function"')
        page.evaluate('''async () => {
          start(other,7);
          releaseEnrollment();
          await pendingRefresh;
        }''')
        assert page.evaluate('showing()') == [7] and page.evaluate('commands') == [11]
        assert not errors, errors
        browser.close()
    print('PASS Chromium: Jellyfin default and manual tracks, live preference changes, queue transitions and delayed-enrollment isolation')


if __name__ == '__main__':
    run()
