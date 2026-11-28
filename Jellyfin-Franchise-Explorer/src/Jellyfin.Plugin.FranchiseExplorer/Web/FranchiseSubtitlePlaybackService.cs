using System.Globalization;
using Jellyfin.Data;
using Jellyfin.Database.Implementations.Enums;
using MediaBrowser.Controller.Library;
using MediaBrowser.Controller.Session;
using MediaBrowser.Model.Session;

namespace Jellyfin.Plugin.FranchiseExplorer.Web;

/// <summary>Applies an explicit franchise subtitle preference when native playback starts.</summary>
public sealed class FranchiseSubtitlePlaybackService(
    ISessionManager sessions, IUserManager users, IMediaSourceManager sources,
    PlaybackSubtitlePolicyStore leases, FranchiseViewerPreferenceStore preferences,
    FranchiseSubtitleTimelineScope timelines)
{
    public async Task ApplyAtStartAsync(PlaybackProgressEventArgs args, int? startingSubtitleIndex)
    {
        var session = args.Session;
        var user = session?.UserId ?? Guid.Empty;
        var device = session?.DeviceId ?? string.Empty;
        var item = args.Item?.Id ?? Guid.Empty;
        if (session is null || user == Guid.Empty || item == Guid.Empty
            || session.NowPlayingItem?.Id != item
            || !PlaybackSubtitleIdentity.OwnsDevice(sessions, user, device)
            || !sessions.Sessions.Any(s => s.Id == session.Id && s.UserId == user && s.DeviceId == device)
            || !session.SupportedCommands.Contains(GeneralCommandType.SetSubtitleStreamIndex)) return;
        var saved = preferences.Get(user);
        leases.TryGet(user, device, item, out var policy);
        // Only explicit enrollment grants a device lease. Timeline fallback
        // must be checked again after a pause or a different session activates.
        if (policy is null && saved is { HasPreference: true, SubtitleEnabled: true }
            && timelines.TryQueue(user, device, item, sessions, out _))
            policy = new PlaybackSubtitlePolicy(true, saved.SubtitleLanguage, DateTimeOffset.UtcNow.AddMinutes(2));
        if (policy?.Enabled != true || saved is { HasPreference: true, SubtitleEnabled: false }) return;
        if (saved.HasPreference) policy = policy with { Language = saved.SubtitleLanguage };
        var account = users.GetUserById(user);
        if (account?.HasPermission(PermissionKind.EnableMediaPlayback) != true || args.Item is null || !args.Item.IsVisible(account)) return;
        var sourceId = string.IsNullOrWhiteSpace(args.MediaSourceId) ? session.PlayState?.MediaSourceId : args.MediaSourceId;
        var source = sources.GetStaticMediaSources(args.Item, false, account)
            .FirstOrDefault(s => string.IsNullOrEmpty(sourceId) || string.Equals(s.Id, sourceId, StringComparison.OrdinalIgnoreCase));
        if (source is null) return;
        if (string.IsNullOrEmpty(policy.Language)) policy = policy with { Language = account.SubtitleLanguagePreference ?? string.Empty };
        var index = PlaybackSubtitlePolicyFilter.SelectIndex(source, policy);
        // A track or title can change while the playback event is processed.
        if (index < 0 || index == startingSubtitleIndex || session.NowPlayingItem?.Id != item
            || session.PlayState?.SubtitleStreamIndex != startingSubtitleIndex) return;
        await sessions.SendGeneralCommand(session.Id, session.Id, new GeneralCommand
        {
            Name = GeneralCommandType.SetSubtitleStreamIndex,
            ControllingUserId = user,
            Arguments = { ["Index"] = index.ToString(CultureInfo.InvariantCulture) }
        }, CancellationToken.None).ConfigureAwait(false);
    }
}
