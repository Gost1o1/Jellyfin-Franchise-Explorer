/* Exercise the Web/native launch bridge and shared preference service together. */
'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const sourceDir=path.join(__dirname,'../src/Jellyfin.Plugin.FranchiseExplorer/Web');
const home=fs.readFileSync(path.join(sourceDir,'franchise-my-media.js'),'utf8');
const service=fs.readFileSync(path.join(sourceDir,'franchise-timeline.js'),'utf8').split('/* Franchise Explorer v0.8.9.5')[0];
const start=home.indexOf('  async function prepareNativeSubtitles(');
const end=home.indexOf('  function nativeSubtitleFailure(',start);
assert(start>=0&&end>start,'Subtitle launch bridge should be present');

const movie='11111111-1111-4111-8111-111111111111';
const auth={AccessToken:'test-token',Id:'server',UserId:'user'};
const requests=[];
let preference={hasPreference:false,subtitleEnabled:false,subtitleLanguage:''};
let accountLanguage='deu';
const ok=value=>({ok:true,status:200,json:async()=>value});
const context={
  window:{},
  location:{pathname:'/jellyfin/web/index.html'},
  localCredentials:()=>auth,
  localIntent:()=>null,
  nativeAndroidQueue:id=>[{Id:id}],
  deviceId:()=> 'device',
  fetch:async(url,options)=>{
    assert.equal(options.headers.Authorization,'MediaBrowser Token="test-token"');
    if(url==='/jellyfin/FranchiseExplorer/ViewerPreferences')return ok(preference);
    assert.equal(url,'/jellyfin/FranchiseExplorer/PlaybackPreferences');
    const request=JSON.parse(options.body);
    requests.push(request);
    const language=request.language||accountLanguage;
    return ok({hasPreference:preference.hasPreference,enabled:request.enabled,subtitleLanguage:request.language,
      language,subtitleStreamIndex:request.enabled?{deu:7,eng:11,fra:13}[language]:null,
      mediaSourceId:request.enabled?'source-a':null});
  }
};
vm.runInNewContext(service+home.slice(start,end),context);

(async()=>{
  let launch=await context.prepareNativeSubtitles(movie);
  assert.equal(launch.subtitleStreamIndex,null,'An unset override preserves the native default track');
  assert(!launch.mediaSourceId,'An unset override preserves native version selection');
  assert.deepEqual(requests.at(-1).itemIds,[movie]);
  assert.equal(requests.at(-1).deviceId,'device');

  preference={hasPreference:true,subtitleEnabled:true,subtitleLanguage:''};
  launch=await context.prepareNativeSubtitles(movie);
  assert.equal(requests.at(-1).language,'','The launch keeps the account default language implicit');
  assert.equal(launch.subtitleStreamIndex,7);
  accountLanguage='eng';
  launch=await context.prepareNativeSubtitles(movie);
  assert.equal(launch.subtitleStreamIndex,11,'Later launches use the current account language');

  preference={...preference,subtitleLanguage:'fra'};
  launch=await context.prepareNativeSubtitles(movie);
  assert.equal(requests.at(-1).language,'fra');
  assert.equal(launch.subtitleStreamIndex,13,'A saved override uses the server-selected real track index');

  preference={...preference,subtitleEnabled:false};
  launch=await context.prepareNativeSubtitles(movie,{subtitleEnabled:true,subtitleLanguage:'fra'});
  assert.equal(requests.at(-1).enabled,false,'The current saved setting overrides an older launch intent');
  assert.equal(launch.subtitleStreamIndex,null,'Turning off the override does not turn off playback subtitles');
  assert(!launch.mediaSourceId);
  console.log('PASS Jellyfin subtitle inheritance and explicit launch overrides in the native playback bridge');
})().catch(error=>{console.error(error);process.exitCode=1;});
