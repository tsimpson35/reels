# JoinLinks 3.0: dev build vs final V3 design

Dev build: JoinLinks Local in iPhone 16 Pro sim (7CA2017D). Live today (Dec 15) the sim sits mid sign-up on the name/handle step, so only that screen was re-captured live; going further would create a real profile. All other dev screens are the Dec 14 captures (build e1a88d8, logged in as test @terence) from ba/, copied here. Dev has no theme switch seen, so dev is light only; dark design shots are listed against the same dev image.
Design wins over Figma everywhere. Rewards and post are excluded.
## Screens missing in dev (no equivalent found / unreachable)
- friend_profile
- community_paid
- community_members
- community_settings
- community_setup
- venue
- text_guests
- ticket
- drafts
- payouts
- map
- booked
- onboard_1
- onboard_3


## home
Dev: diff/dev_home_light.png | Ours: /private/tmp/claude-501/s/403183013620/fig/all/light_home.png, dark_home.png
- [ ] Home: Section order differs. Final: My Links / Communities switch, then your Links row (Chill by the Pool, Going pill), then "What's going on in Inglewood" posts, then "Join a community (subtext "Everything starts in the group chat")" with photo cards and Active now badge. Dev: Communities row, then "Join the plans", then "Popular this week" flyer cards.
- [ ] Home: Rename "Join the plans" to "What's going on in <area>", with the area name itself as the orange tappable picker (15px/700 #A5391C) inline in the title. Dev puts "Los Angeles v" as a separate right-aligned control.
- [ ] Home: Remove "Popular this week" from Home. Final replaces it with "Join a community (subtext "Everything starts in the group chat")" (cover photo, "Active now" green-dot pill, title, 2-line blurb, member faces + "+48 more").
- [ ] Home: Post cards on Home need the friend-faces row ("Carla +9") plus like / comment count / share. Dev cards show only the icons, with no faces and no counts.
- [ ] Home: Dev has an inline "Who's down for... / Post" composer card as the second card in the row. Final has no composer on Home; posting lives on Feed.
- [ ] Home: Inbox icon: final uses a chat bubble with a red count badge (#E0344B, 10px/700 white, radius 9px). Dev uses an envelope with no badge.
- [ ] Home: Hamburger shows a red unseen dot in final (Help & how-to is new). Dev has no dot.
- [ ] Home: Profile tab: final shows the user's avatar photo in the tab bar. Dev shows a generic person icon.
- [ ] Home: Segment labels "My Links" 13px/700 #111 and inactive "Communities" 13px/600 #A8A29E. Dev is about 17px with the active tab on the right.
- [ ] Home: Link row titles 15px/600 #111, meta 13px/400 #6B6B73. Status pill ("Going"/"Hosting") is 12px/600 #A5391C on #F6DED3, radius 14px.
- [ ] Home: Community rows show role plus a request count in orange ("Admin · 3 requests" 13px/600 #A5391C) and a red count badge (12px/700, radius 11px, #E0344B).
- [ ] Home: Background gradient: linear #F7D3BF 0%, #F5E0D4 22%, #F3ECE7 48%, #F0ECE9 70%. Dev peach is lighter and fades sooner.
- [ ] Home: Missing cover images: final always shows a real image. Dev shows a grey placeholder tile (Harbor Lane Readers).
- [ ] Messaging icon and badge (everywhere): Dev uses an ENVELOPE outline icon (about 30px, 2px stroke, black) top-right on Home, Feed and Discover, with NO unread badge. Final uses a CHAT BUBBLE (ic chat, 24px, stroke 2, #111) with a red count badge.
- [ ] Messaging icon and badge (everywhere): Badge spec: #E0344B fill, white 10px/700, radius 9px, 2px white border, padding 0 4px, top-right of the icon at (+28,+1). Shows the total unread (11 on Home/Feed, 12 when the RSVP thread arrives).
- [ ] Messaging icon and badge (everywhere): Inside Inbox: the tab badges are 10.5px/700 on #E0344B, radius 9px, inline and centered next to "Messages" and "Activity". Dev Inbox tabs have no badges.
- [ ] Messaging icon and badge (everywhere): The hamburger also gets a 7px red dot when Help & how-to is unseen.
- [ ] Image placeholders / missing covers: Dev renders missing images as a grey tile with a picture icon (Harbor Lane Readers) or a flat peach block with a letter (community page). The final never shows a placeholder: covers are required at create, and fallbacks are a blurred brand photo.
- [ ] Image placeholders / missing covers: Recommendation: require a cover on create. For legacy data use a #F6DED3 tile with the community's initials in #A5391C 800 (not purple), plus a blurred flyer for Links.

## feed
Dev: diff/dev_feed_light.png | Ours: /private/tmp/claude-501/s/403183013620/fig/all/light_feed.png, dark_feed.png
- [ ] Feed: Story rail: final shows Your story plus rings for communities, Links and people (Caribbean..., Young bLAck..., Chill by the Pool, Soundroom...). Dev shows only "Your story".
- [ ] Feed: Posts with a Link: final embeds a Link card in the post (thumbnail, title, date, orange "View" button on a light peach card). Dev posts are text only.
- [ ] Feed: Author rows need a verified/host badge, then "14h · Baldwin Hills" (time · neighborhood). Dev shows only "8w" with no place.
- [ ] Feed: Engagement row: final has a friend-faces stack + "JenniferL +7" on the left. Dev has none.
- [ ] Feed: "5 people are in. Make it a Link" nudge (13.5px/600 #A5391C) on posts with replies is missing in dev.
- [ ] Feed: Title "Feed" 17px/800. Story labels 12px/400 #111. Prompt chips 12.5px/600 #5C524C on #FAF7F5, radius 14px. Dev chips are orange text with a hairline border.
- [ ] Feed: Author name 16px/600, meta 12px/400 #6B6B73, "+6" 13.5px/400, name in faces row 13.5px/600.
- [ ] Feed: The "+" on Your story is 18px/600 white on #A5391C, radius 14px.
- [ ] Feed: Inbox icon and badge: same as Home.

## discover
Dev: diff/dev_discover_light.png | Ours: /private/tmp/claude-501/s/403183013620/fig/all/light_discover.png, dark_discover.png
- [ ] Discover / Links: Tab pills: final uses three separate floating pills (13px/700, radius 20px). Active is white on #A5391C, inactive is #111 on white. Dev uses one grey segmented control with full-width cells.
- [ ] Discover / Links: Today row: final always fills it (TONIGHT badge, bookmark, flyer card). Dev shows a "No Links in this window yet." empty row. Fall back to the next upcoming Links rather than showing an empty row.
- [ ] Discover / Links: Add the "Our Picks" section with a SPONSORED tag (10.5px/800 #A5391C on #FBEDE6, radius 10px) and FEATURED cards. It is missing in dev.
- [ ] Discover / Links: Card meta: final shows "Starting at Free" / "4 going" with a faces stack. Dev shows "0 going". Hide zero counts ("Be the first to go").
- [ ] Discover / Links: First-run tour overlay (1 of 4) blocks the screen in dev. Final shows one onboarding sheet, not a 4-step coach mark on every tab.
- [ ] Discover / Links: Section title 16.5px/700. "See more" 12.5px/700 #A5391C on rgba(165,57,28,.09), radius 14px.
- [ ] Discover / Links: TONIGHT badge 10px/700 white on rgba(18,18,20,.4), radius 10px.
- [ ] Discover / Links: Card title 14px/700, date 12px/400 #6B6B73, going line 12px/400 #8B8B93.
- [ ] Discover / Communities: Final opens on "Trending" community cards (cover photo, avatar, name, 2-line blurb, member count, full-width "Join" button), then "Our Picks". Dev opens on a search-by-description bar, sort chips (All/Biggest/Newest/Comedy), "Your communities" and an empty state.
- [ ] Discover / Communities: Remove the second search bar ("Describe it, like...") and the back chevron row. Final has one search at the top.
- [ ] Discover / Communities: Remove the "Your communities" strip from Discover. It lives on Home and Profile.
- [ ] Discover / Communities: The "Nothing here yet / Start community" empty state should not show for an area that has communities. Dev says "That's everything in Los Angeles for now" with zero shown.
- [ ] Discover / Communities: Join button: peach (#F6DED3) with #A5391C text, full card width, radius about 20px.
- [ ] Discover / Communities: Member count 12px/400 grey under the blurb.

## inbox
Dev: diff/dev_inbox_light.png | Ours: /private/tmp/claude-501/s/403183013620/fig/all/light_inbox.png, dark_inbox.png
- [ ] Inbox: Compose: final uses a floating orange round compose button bottom-right. Dev has a "New" pill in the header.
- [ ] Inbox: Unread state: final shows bold names, a red unread dot at the right and count badges on the Messages (4) and Activity (7) tabs. Dev has none.
- [ ] Inbox: Group chats show the community photo and the last message with the sender ("Marcus left the chat"). Dev rows have an empty preview line.
- [ ] Inbox: Title "Inbox" 20px/700. Tabs 15px: active 600 #111 on white, inactive 500 #8A7F78. Badges 10.5px/700 white on #E0344B, radius 9px.
- [ ] Inbox: Row name 16px/700 (unread) or 600 (read). Preview 14px/400 (#111 unread, #6B6B73 read). Time 12px/400 #6B6B73.
- [ ] Inbox: "Need help? Message the JL Team" line is 13px, link 700 #A5391C. It matches dev.
- [ ] Inbox / Activity: Final groups into NEEDS YOU (actionable: "Post Thursday Trivia for Dec 10? Post / Skip / End series", "3 people want to join", "2 friend requests" with red dots), YOUR LINKS ("Time changed · Chill by the Pool - Now starts 30 min later. Same spot."), and EARLIER. Dev has YOUR LINKS / EARLIER with no actions.
- [ ] Inbox / Activity: Rows need real avatars or Link thumbnails. Dev uses initials bubbles (VH, LH, AR).
- [ ] Inbox / Activity: Inline actions ("Post / Skip / End series") are missing in dev.
- [ ] Inbox / Activity: Section labels 11px/700 uppercase letter-spaced grey. Bold actor name + regular rest, 14px. Time 12px grey on its own line.
- [ ] Inbox / Activity: Unread dot 8px #A5391C at right.

## venues
Dev: diff/dev_venues_light.png | Ours: /private/tmp/claude-501/s/403183013620/fig/all/light_venues.png, dark_venues.png
- [ ] Discover / Marketplace (Venues): The search placeholder changes per tab. Final: "Describe the venue or service you need". Dev keeps the generic search and adds a second "Describe what you're looking for" AI bar plus a "Marketplace" header with Venues/Services/Classes sub-tabs and a sliders button.
- [ ] Discover / Marketplace (Venues): Remove the stacked second tab row (Venues / Services / Classes) and the filters button. Final groups into themed rows ("Affordable", "Our Picks", "Birthdays", "Day parties", "Dinner parties", "Workshops") with "See all".
- [ ] Discover / Marketplace (Venues): Venue cards: final shows a real photo, a price pill ("Free"), the name and the neighborhood. Dev shows a grey placeholder with "LOS ANGELES" and a heart.
- [ ] Discover / Marketplace (Venues): Section title 16.5px/700. "See all" pill matches "See more".
- [ ] Discover / Marketplace (Venues): Price pill: white text on dark translucent, bottom-right of the photo.

## my_profile
Dev: diff/dev_my_profile_light.png | Ours: /private/tmp/claude-501/s/403183013620/fig/all/light_my_profile.png, dark_my_profile.png
- [ ] Profile: Add the bio line under the name ("Building JoinLinks. Always down for a new spot.") and the verified badge next to the name.
- [ ] Profile: Remove "IRL Friends 0" and "My donations" rows from the profile body. Final has only Edit/Share, the Your communities card, then Photos/Links/Posts.
- [ ] Profile: Level / points card: dev shows "Level... Points to next level: 5" at the bottom. Final does not show it on Profile (rewards live in menu).
- [ ] Profile: Photos grid: final is 3-up with an "add" tile. Dev shows a single add tile.
- [ ] Profile: First-run coach mark ("1 of 3 Make it yours") overlays the dev profile.
- [ ] Profile: Handle header 18px/600. Name 20px/700. IG link 14px/600 #A5391C.
- [ ] Profile: Edit profile / Share profile: 14.5px/700, radius 22px. Edit is white on #A5391C, Share is #A5391C on white.
- [ ] Profile: Your communities 15px/700, "+5 more" 12.5px/600 #A5391C. Tabs 15px: active 600 #111, inactive 500 #8E8E96.
- [ ] Edit profile: Field order in final: Name, Handle, Birthday (locked), Occupation, College, Instagram, Bio, Photos (with MAIN tag), then "Update my algorithm" and "Get verified" rows, then a "Save profile" button. Dev: Name, Handle, Instagram, Birthday, Occupation... Move Instagram below College.
- [ ] Edit profile: Add the College field ("Search your college"). It is missing in dev.
- [ ] Edit profile: Photo change: final uses a text link "Change profile photo" (14px/700 #A5391C) under the avatar. Dev uses a grey bordered button.
- [ ] Edit profile: Remove the "Available" green helper under handle unless the handle changed.
- [ ] Edit profile: Labels 13px/600 #6B6B73 uppercase. Inputs: white fill, no visible border, radius about 16px. Dev uses a 1px brown border on every field.
- [ ] Edit profile: Header Save 13px/600 white on #A5391C, radius 18px. Bottom Save profile 15px/600, radius 25px.
- [ ] Edit profile: Birthday locked field is greyed with a lock icon and "Contact the JL Team to change" 12.5px #8A7F78. It matches dev, but final shows the value ("March 1999").

## friend_profile (NOT IN DEV / not reached)
Dev: none | Ours: /private/tmp/claude-501/s/403183013620/fig/all/light_friend_profile.png, dark_friend_profile.png
- [ ] Profile: Add the bio line under the name ("Building JoinLinks. Always down for a new spot.") and the verified badge next to the name.
- [ ] Profile: Remove "IRL Friends 0" and "My donations" rows from the profile body. Final has only Edit/Share, the Your communities card, then Photos/Links/Posts.
- [ ] Profile: Level / points card: dev shows "Level... Points to next level: 5" at the bottom. Final does not show it on Profile (rewards live in menu).
- [ ] Profile: Photos grid: final is 3-up with an "add" tile. Dev shows a single add tile.
- [ ] Profile: First-run coach mark ("1 of 3 Make it yours") overlays the dev profile.
- [ ] Profile: Handle header 18px/600. Name 20px/700. IG link 14px/600 #A5391C.
- [ ] Profile: Edit profile / Share profile: 14.5px/700, radius 22px. Edit is white on #A5391C, Share is #A5391C on white.
- [ ] Profile: Your communities 15px/700, "+5 more" 12.5px/600 #A5391C. Tabs 15px: active 600 #111, inactive 500 #8E8E96.

## event
Dev: diff/dev_event_light.png | Ours: /private/tmp/claude-501/s/403183013620/fig/all/light_event.png, dark_event.png
- [ ] Event page: RSVP bar: final pins a 3-button bar (Going / Maybe / Can't go, with emoji), which animates in (jlRbarIn: translateY 40px, scale .96 to 1). Dev shows "From $28.52" + a disabled grey "Get tickets" button. Get tickets must work, and free Links need the RSVP bar.
- [ ] Event page: Hero: final flyer is full-bleed, about 60% of the screen. Dev crops to about 25%.
- [ ] Event page: Date line: final reads "Saturday, Sep 19 · 7:00 to 10:00 PM" with start and end time, plus a TENTATIVE badge and "The host may still move this. RSVP and we tell you if it changes." when the date is tentative. Dev shows start only.
- [ ] Event page: Host row ("Host" + avatar) and guest faces sit under the date in final. Dev has no host or proof of who is going.
- [ ] Event page: Dev "When: Saturday, December 5, 2026 at 8:00 PM..." duplicates the date inside the description. Strip it.
- [ ] Event page: Title 28px/800 in final. Dev title is a heavier system-looking font; use Poppins 800.
- [ ] Event page: Back / share / save are circular translucent buttons in both; final uses a white 60% blur.
- [ ] RSVP confirmation: Final: tapping Going plays a full-screen "You're in" moment (blurred flyer-mosaic background, JL logo pop, "You're in" / "Ticket saved in Tickets"), then opens a share sheet: event mini-card, Post to feed / Instagram Story / Copy link / Contacts, and "Send to" friend avatars.
- [ ] RSVP confirmation: Not captured in dev. I did not RSVP on the dev backend, and Get tickets was disabled. Matt should confirm dev has any confirmation state; Nov builds had none.
- [ ] RSVP confirmation: Motion spec: overlay jlcfIn (opacity .22s ease-out); card jlcfCard (translateY 14px, scale .92 to 1); logo jlcfPop (scale 0, rotate -20deg to 0); ring jlcfRing (scale 1 to 1.9, fade .6 to 0); backdrop blur(14px) saturate(1.2) on rgba(251,246,242,.72).
- [ ] RSVP confirmation: Button press: jlRpick 0.9 to 1.06 to 1 scale. Emoji jlEm 0.4 to 1.45 to 1 with a wiggle.

## community
Dev: diff/dev_community_light.png | Ours: /private/tmp/claude-501/s/403183013620/fig/all/light_community.png, dark_community.png
- [ ] Community page: Final hero is the community's cover photo, full-width about 35%. Dev shows a flat peach block with a letter "H" when there is no cover. Require a cover, or use a photo fallback.
- [ ] Community page: Meta line: final reads "Greater LA · 1.2k members · Outdoors". Dev shows only "88 members".
- [ ] Community page: Primary CTA: final reads "Join" (non-member). Dev reads "Join the chat" for a member. Check the state logic.
- [ ] Community page: Final has an "About" card (origin story) and rows (Where, Members...). Dev has tabs Upcoming / Posts / Chats / Photos with a spinner.
- [ ] Community page: Logo avatar overlaps the hero bottom-left with a white 3px ring in both. Final avatar is a photo.
- [ ] Community page: Title 22px/800 in final.

## community_paid (NOT IN DEV / not reached)
Dev: none | Ours: /private/tmp/claude-501/s/403183013620/fig/all/light_community_paid.png, dark_community_paid.png
- [ ] Community page: Final hero is the community's cover photo, full-width about 35%. Dev shows a flat peach block with a letter "H" when there is no cover. Require a cover, or use a photo fallback.
- [ ] Community page: Meta line: final reads "Greater LA · 1.2k members · Outdoors". Dev shows only "88 members".
- [ ] Community page: Primary CTA: final reads "Join" (non-member). Dev reads "Join the chat" for a member. Check the state logic.
- [ ] Community page: Final has an "About" card (origin story) and rows (Where, Members...). Dev has tabs Upcoming / Posts / Chats / Photos with a spinner.
- [ ] Community page: Logo avatar overlaps the hero bottom-left with a white 3px ring in both. Final avatar is a photo.
- [ ] Community page: Title 22px/800 in final.
- [ ] Checkout: Needs a ticketed Link. Dev "Get tickets" was disabled, so it could not be reached.

## community_members (NOT IN DEV / not reached)
Dev: none | Ours: /private/tmp/claude-501/s/403183013620/fig/all/light_community_members.png, dark_community_members.png
- [ ] Community members: Search members, rows with verified badge + role pill (Organizer / Member v / Admin v). Needs admin in dev.

## community_settings (NOT IN DEV / not reached)
Dev: none | Ours: /private/tmp/claude-501/s/403183013620/fig/all/light_community_settings.png, dark_community_settings.png
- [ ] Community settings: PEOPLE: Join requests (3 waiting, red badge), Members and co-leaders, Joining rules; MONEY AND CHAT: Money (Free to join), Chat rules; Delete community. Needs admin.
- [ ] Edit community: Cover, logo, Name, Area, Description, What it's about chips, Save pill in the header. Dev requires community admin; the test account is only a Member.

## community_setup (NOT IN DEV / not reached)
Dev: none | Ours: /private/tmp/claude-501/s/403183013620/fig/all/light_community_setup.png, dark_community_setup.png
- [ ] Community setup checklist: "Inglewood Bible Study is live", progress 5 of 5, steps (Add co-leaders, Who can join, How often you meet, Welcome post, Share it), "Go to your community". Not reached in dev (would create a community).

## create_link
Dev: diff/dev_create_link_light.png | Ours: /private/tmp/claude-501/s/403183013620/fig/all/light_create_link.png, dark_create_link.png
- [ ] Create a Link (the + button): Mode switcher: final puts a black pill at the BOTTOM (LINK / COMMUNITY / VENUE, uppercase, swipeable left/right) with a one-time hint bubble: "Make a Link, start a community, or list your venue". Dev puts a top segmented bar reading Link / Community / Marketplace.
- [ ] Create a Link (the + button): Rename the third mode "Marketplace" to "Venue".
- [ ] Create a Link (the + button): Flyer area: final opens on a sample cover photo with "Drafts" (left) and "Upload flyer" (right) pills on it. Dev opens on an empty dashed grey box with "Add a flyer" + "Change flyer".
- [ ] Create a Link (the + button): Date and Time come prefilled (next Saturday 7:00 PM, "Starts" label). Dev fields are blank.
- [ ] Create a Link (the + button): Location: final has one "Venue or address" field + "Make it virtual" + "Need a space? Book a venue". Dev lacks "Book a venue".
- [ ] Create a Link (the + button): Add the cost field ("Cost, if any (pay at the spot, like $30)") on RSVP mode. Dev is missing it in the first fold.
- [ ] Create a Link (the + button): Close button: final is a circular translucent X over the photo. Dev has an X inside the top bar.
- [ ] Create a Link (the + button): Sticky pill appears with a 1.1s left-right nudge (500ms delay), and the hint fades out after 3.5s (opacity .4s).
- [ ] Create a Link (the + button): "Name your Link" placeholder is a large grey 800-weight title. RSVP / Sell tickets / Outside tickets are segmented, active RSVP white on #A5391C.
- [ ] Create a Link (the + button): "+ End time" and "Not locked in? Tentative or TBD" sit on the SAME line in final. They are two lines in dev.
- [ ] Create a Link (the + button): Dev field labels have a red left icon AND a grey right icon. Final has only the left icon plus an inline "Starts" label.

## create_community
Dev: diff/dev_create_community_light.png | Ours: /private/tmp/claude-501/s/403183013620/fig/all/light_create_community.png, dark_create_community.png
- [ ] Create a Community: Cover: final shows a real group photo with the logo circle overlapping bottom-left, plus "+ Add logo" and "Change cover". Dev shows an empty dashed "Add a cover" box.
- [ ] Create a Community: Area field placeholder: final reads "Area or college, like Inglewood or USC". Dev reads "Area, like South LA" with a "Choose" button. Add college support.
- [ ] Create a Community: Interest chips: final shows a short set (Outdoors, Game Night, Faith, Fitness, Nightlife, Networking, Food...) with "Just the basics for now" copy. Dev shows 22+ chips in a long wrap.
- [ ] Create a Community: Primary action: final has a full-width sticky "Start community" button above the mode pill. Dev shows no visible CTA in the first fold.
- [ ] Create a Community: "WHAT IT'S ABOUT" label is uppercase, small, letter-spaced grey.
- [ ] Create a Community: Chips are borderless light pills in final. Dev chips match closely; reduce the count.

## list_venue
Dev: diff/dev_list_venue_light.png | Ours: /private/tmp/claude-501/s/403183013620/fig/all/light_list_venue.png, dark_list_venue.png
- [ ] List a venue: Final skips "What are you listing?". Venue mode goes straight to the venue form: hero photo, "+ Add photos", then an import card "Already on Peerspace or Giggster? Paste it and JL AI fills in your photos, details and pricing." with a https:// field, "Fill it in for me", and "No link? Fill it in manually".
- [ ] List a venue: Dev shows a 3-option chooser (Venue / Service / Class). Final lists venues only from this mode. Drop Service/Class from create for beta, or move them behind Venue.
- [ ] List a venue: Add back (<) and close (X) at the top. The mode pill sits at the bottom, same as Create Link.
- [ ] List a venue: "Fill it in for me" button is peach #F6DED3 with orange text and a sparkle icon.
- [ ] Venue listed confirmation: Green check, "Your space is listed", review note, "Share on the feed", "Share to Instagram or friends", "View my listing". Needs a submitted listing.

## venue (NOT IN DEV / not reached)
Dev: none | Ours: /private/tmp/claude-501/s/403183013620/fig/all/light_venue.png, dark_venue.png
- [ ] Venue page: Final venue page: photo hero with "View all 5 photos", VENUE eyebrow, name, area chip + "New listing", three stat tiles (CAPACITY 150 / AVAILABILITY Every day / MIN. HOURS 2 hr min), About the space, Great for chips, and a sticky full-width "Submit an Offer" button.
- [ ] Venue page: Not captured in the dev build this pass (dev venue cards were placeholder QA rooms). Older Figma had no booking path. Make sure the offer CTA exists.
- [ ] Venue page: Stat tiles: white, radius about 16px, orange icon, 10px uppercase label, 15px/700 value.

## hosting
Dev: diff/dev_hosting_light.png | Ours: /private/tmp/claude-501/s/403183013620/fig/all/light_hosting.png, dark_hosting.png
- [ ] Hosting tools: Final opens on the Link you host (cover thumb "Rooftop Day Party · Sat Dec 5th · 2pm") with tools under it: Text your guests, Show guest list (toggle), Tickets, Sales, Stats, Check in guests, Refunds, Payouts, Boost this Link ($50 · top of Home for 3 days). Dev has an "Organizing / This Link" segmented control, "Host a Link to see your tools." and a long generic list (Edit Link, Team, Guest contacts, Share to a community...).
- [ ] Hosting tools: Add the inline "Show guest list" toggle (final: orange iOS switch).
- [ ] Hosting tools: Remove Edit Link, Team, Guest contacts and Share to a community from this list. They are not in the final tool list.
- [ ] Hosting tools: Final also has a "Hosting" overview screen (hostall): stat tiles "1 Link / 38 going / $1,240 to pay out", a Payouts row and "Your Links". Dev has no overview.
- [ ] Hosting tools: Each row: icon in a peach rounded tile, title 14px/600, sub 12px grey. Dev rows use bare red outline icons at 17px titles.
- [ ] Check in guests: QR scanner box "Point at the guest's QR code", "0 checked in - Rooftop Day Party · 38 expected", "Scan a ticket", "Guest list". Needs a hosted Link in dev.
- [ ] Sales and stats: $0.00, tiers with sold counts, This week Views/Saves/Shares, "Boost this Link". Needs host.

## text_guests (NOT IN DEV / not reached)
Dev: none | Ours: /private/tmp/claude-501/s/403183013620/fig/all/light_text_guests.png, dark_text_guests.png
- [ ] Text your guests: WHO GETS IT radio list (Going 27, Early Bird 14...), MESSAGE templates (Reminder / Address / Running late / Date), counter 73/300, "Also post it in the Link chat". Needs host.

## past_links
Dev: diff/dev_past_links_light.png | Ours: /private/tmp/claude-501/s/403183013620/fig/all/light_past_links.png, dark_past_links.png
- [ ] Past Links: Header and sub copy match. Dev never finished loading (spinner) for the test account. Final rows: 44px flyer thumb, title 14px/700, "Sat Nov 21 · Leimert Park" 12px grey, status line in #A5391C ("Went · 3 photos", "Hosted · 42 checked in"), chevron.

## wallet
Dev: diff/dev_wallet_light.png | Ours: /private/tmp/claude-501/s/403183013620/fig/all/light_wallet.png, dark_wallet.png
- [ ] Tickets: Remove the "Wallet - Your JoinLinks balance, read only" row from the Tickets screen. Final Tickets is just the empty state or the ticket list.
- [ ] Tickets: Menu label in final is "My Tickets".
- [ ] Tickets: Empty state: ticket icon, "No tickets yet" bold, sub "Tickets you buy or RSVP to show up here." It matches dev.

## ticket (NOT IN DEV / not reached)
Dev: none | Ours: /private/tmp/claude-501/s/403183013620/fig/all/light_ticket.png, dark_ticket.png
- [ ] Ticket detail: Renders the Tickets empty state without a ticket id. The dev account has no tickets.

## drafts (NOT IN DEV / not reached)
Dev: none | Ours: /private/tmp/claude-501/s/403183013620/fig/all/light_drafts.png, dark_drafts.png
- [ ] Drafts: Empty state "No drafts yet - Start a Link and tap Save as draft. It waits here until you post it." Dev drafts entry is not exposed outside Create.

## payouts (NOT IN DEV / not reached)
Dev: none | Ours: /private/tmp/claude-501/s/403183013620/fig/all/light_payouts.png, dark_payouts.png
- [ ] Payouts: "Get set up to sell" with 3 steps (Who you are, Where money goes, Verify it is you), "Set up with Stripe". Needs host.
- [ ] Set up payouts (Stripe): "0 of 3 done", 3 steps, disabled "Finish and start selling". Needs host.

## map (NOT IN DEV / not reached)
Dev: none | Ours: /private/tmp/claude-501/s/403183013620/fig/all/light_map.png, dark_map.png
- [ ] Map view: List view / Map / Filter pills, flyer pins with name + price, bottom Link card with "Notify me". No map view in dev.

## booked (NOT IN DEV / not reached)
Dev: none | Ours: /private/tmp/claude-501/s/403183013620/fig/all/light_booked.png, dark_booked.png
- [ ] Booking sent / booked confirmation: Needs a real booking id; the final renders the same "Your space is listed" layout without one. Not reachable in dev without submitting an offer (a real action).

## onboard_1 (NOT IN DEV / not reached)
Dev: none | Ours: /private/tmp/claude-501/s/403183013620/fig/all/light_onboard_1.png, dark_onboard_1.png
- [ ] Sign in: code entry (OTP): Final: back arrow, 4-segment progress (segment 1 #A5391C, rest #E6E6EA, 4px tall, radius 2), "Enter the code" 22px/800, "Six little numbers and you are in.", 6 boxes 58px tall (radius 16, 1px #DDD6D0 border, white), "Resend code" in orange. Prototype-only test banner in red; do not ship it.
- [ ] Sign in: code entry (OTP): Dev: not reached.
- [ ] Sign in: phone number sheet: Final: bottom sheet over the blurred welcome screen. Title "What's your number?" 20px/700, sub "We'll text you a code. No passwords, ever.", a field with the US flag and +1 on #ECEDF1, the legal line "Hosts of Links you join can text you updates. Reply STOP anytime.", and "Send code" (#A5391C, radius 25).
- [ ] Sign in: phone number sheet: Dev: not reachable (welcome CTAs did not respond). I typed nothing.

## onboard_2
Dev: diff/dev_onboard_2_light.png | Ours: /private/tmp/claude-501/s/403183013620/fig/all/light_onboard_2.png, dark_onboard_2.png
- [ ] onboard_2: dev subtitle 'This is how people find you after the function.' → design 'So your people can find you.'
- [ ] onboard_2: dev has a plain photo circle → design has the dashed-ring photo circle with 4 floating friend faces and an 'Add a profile pic' caption under it (photo REQUIRED to continue)
- [ ] onboard_2: dev fields are grey-filled with dark outline and no labels ('Your name', '@ handle') → design has 'FIRST NAME' / 'HANDLE' caps labels over white rounded fields, placeholders 'First name' / '@yourhandle' with orange @
- [ ] onboard_2: dev Continue pinned to the bottom of the screen → design Continue sits directly under the handle field
- [ ] onboard_2: dev progress bar segments are brighter orange (#E05A24-ish) → design uses brand #A5391C
- [ ] onboard_2: dev back chevron does nothing on this step (tap had no effect) → design back returns to the code step
- [ ] onboard: dev fires the iOS notification prompt cold on the name step → design asks notifications later behind a pre-prompt (see sys_perm_notif)
- [ ] Onboarding: name + handle + photo: Final: progress 2/4, "Who's linking up?", "So your people can find you.", a peach photo circle with an orange + badge ("Takes 2 secs and is worth it"), YOUR NAME and HANDLE (@) fields, Continue.
- [ ] Onboarding: name + handle + photo: Dev: not reached.
- [ ] Onboarding: profile photo REQUIRED (NEW Dec 14): Final: on "Who's linking up?", Continue is blocked without a photo. The toast "Add a profile photo to keep going" shows at the top. The subtext under the photo circle reads "Required. Takes 2 secs".
- [ ] Onboarding: profile photo REQUIRED (NEW Dec 14): Dev: onboarding was not reachable (sign-in is blocked on a fresh install, and sign-out is not allowed). Matt: make the photo required, both server- and client-side.
- [ ] Onboarding: profile photo REQUIRED (NEW Dec 14): Vibes step: chips are smaller so all 31 fit on one screen with Continue underneath. "A little about you" subtitle is now "Helps us find you your people."

## onboard_3 (NOT IN DEV / not reached)
Dev: none | Ours: /private/tmp/claude-501/s/403183013620/fig/all/light_onboard_3.png, dark_onboard_3.png
- [ ] Onboarding: vibes (interests): Final: progress 3/4, "What's your vibe?", "Pick a few and we will line up your feed.", about 30 chips in a 3-column wrap (Basketball, Pickleball, Run Club... Dating, Volunteering).
- [ ] Onboarding: vibes (interests): Dev: not reached.

## login
Dev: diff/dev_login_light.png | Ours: /private/tmp/claude-501/s/403183013620/fig/all/light_login.png, dark_login.png
- [ ] Logged out: welcome / sign-in entry: BUG: on a fresh install (iPhone 16 simulator) neither "Continue with phone" nor "Sign in another way" opened anything after 2 taps each. Sign-in is blocked. Confirm on device.
- [ ] Logged out: welcome / sign-in entry: Photos: dev cycles generic stock photos (mixed ages and races, including seniors on a bench). Final uses real JoinLinks community photos (young Black adults at actual events). Swap the image set and keep the brand race-neutral in copy only.
- [ ] Logged out: welcome / sign-in entry: Layout: dev uses a 3-tile grid (1 wide + 2 square) with hard 2px black seams. Final uses one full-bleed photo with a soft bottom fade to #141211.
- [ ] Logged out: welcome / sign-in entry: Sub copy: final reads "Your people, your plans, all in one place." Dev reads "LA's parties, communities and venues, all in one place."
- [ ] Logged out: welcome / sign-in entry: UPDATED Dec 14: "Continue with phone" and the "Sign in another way" link now sit higher on the screen. Dev has the same link, so it now MATCHES. Its sheet must be Apple (black), Google and email (white, outlined), with the footnote "No passwords, ever. We text or email you a code." See the sys_altsignin row.
- [ ] Sign in another way sheet (NEW Dec 14): Final: "Sign in another way" opens a bottom sheet titled "Sign in another way", with the sub "Pick what you used last time." Buttons are 54px tall with a 27px radius and Poppins 600 16px: Continue with Apple (black), Continue with Google (white, 1.5px #E3DDD8 border, colored G), Continue with email (white, outlined, mail icon).
- [ ] Sign in another way sheet (NEW Dec 14): Footnote 12px #8A817B: "No passwords, ever. We text or email you a code." followed by the Terms line.
- [ ] Sign in another way sheet (NEW Dec 14): Dev: the link exists, but on a fresh install it did not open anything after 2 taps. Wire it to this sheet, and use codes only (no password field).
- [ ] Splash / app launch: Dev shows a blank beige screen on cold launch; no splash at all. Final has a photo-mosaic splash: 3-column grid of community photos on dark, JL logo in the middle.
- [ ] Splash / app launch: Add the logo intro motion: logo scales 0 to 1 with a -25deg to 0 rotation (keyframe jllogo), tiles fade/rise in (jlinUp: opacity 0 to 1, translateY 12px to 0), then hand off to Home.
- [ ] Splash / app launch: Respect reduce-motion: final disables the mosaic animation under prefers-reduced-motion.
- [ ] Splash / app launch: Logo color on splash is brand orange on a dark scrim, not the tan header logo.
- [ ] First-run Home tour: 6 steps (NEW Dec 14): Final order: 1 See who's down (the "What's going on in <area>" cards), 2 Change where you're at (the area chip, locopen), 3 Join a group chat to keep up, 4 Discover ("Find out what Links, communities and venues are happening near you.", bottom tab), 5 Make something (+), 6 Messages and notifications (header chat icon). The last button reads "Got it".
- [ ] First-run Home tour: 6 steps (NEW Dec 14): Card in light mode: white #FFFFFF, 1px #EFE7E1 border, shadow 0 18px 40px rgba(40,20,10,.22). Title #1B1716, body #6B5F58. Next pill: #1B1716 with white text, 38px tall, radius 19, 700 14px. Back: a 38px round #F3EEE9 button with an arrow. Skip: #A79C94. Progress dashes: #E6DDD6, active #1B1716.
- [ ] First-run Home tour: 6 steps (NEW Dec 14): Card in dark mode: dark glass, white text, white Next pill (see the final_dk_v_tour_* images).
- [ ] First-run Home tour: 6 steps (NEW Dec 14): Spotlight: a 20px-radius hole with a 2px white ring and a rgba(12,8,6,.55) scrim, moving over .3s ease.
- [ ] First-run Home tour: 6 steps (NEW Dec 14): Dev: the tour seen earlier was 4 steps ("1 OF 4") with different targets and copy. Rebuild it to this 6-step order and this card.
- [ ] First-run Home tour: 6 steps (NEW Dec 14): Steps 2-6 images: final_v_tour_h2 ... h6. Dark: final_dk_v_tour_h1 ... h6.

## thread
Dev: diff/dev_thread_light.png | Ours: /private/tmp/claude-501/s/403183013620/fig/all/light_thread.png, dark_thread.png
- [ ] Chat thread: Final adds a "Turn on notifications for this chat only / Turn on" banner under the header (dismissible X). Dev has none.
- [ ] Chat thread: Composer: final is one pill with "+" left, "Message" and a round orange mic/send right. Dev has separate "+" and mic circles plus a faded send circle.
- [ ] Chat thread: Header right: final shows a bell (chat notifications). Dev shows a 3-dot menu.
- [ ] Chat thread: Their bubble: white, radius 18px, 14px text. My bubble: #A5391C white text. Sizes match dev; keep.

## see_all
Dev: diff/dev_see_all_light.png | Ours: /private/tmp/claude-501/s/403183013620/fig/all/light_see_all.png, dark_see_all.png
- [ ] See all Links (grouped by date): Dev "See more" (Popular this week) is close to the final structure: dark list, area dropdown, All / Popular / Free pills, a date strip, a "SATURDAY · NOV 21" header, flyer cards and a floating Map pill. Keep it.
- [ ] See all Links (grouped by date): Header: final shows a back arrow + "Links" title + search icon on the LIGHT gradient. Dev shows a dark screen with a "Popular this week 🔥" pill title and an orange sliders button. Remove the sliders button (filters live in the pills).
- [ ] See all Links (grouped by date): Date strip: final always starts with TODAY and shows every day (TODAY 14, FRI 18, SAT 19, SUN 20, MON 21, TUE 22, WED 23) in 32px square tiles. Dev shows only days that have Links (TUE 15, THU 17, SUN 20) as large pills.
- [ ] See all Links (grouped by date): Section header: final uses "TONIGHT · DEC 14" in #A5391C 13px/800 with a hairline rule. Dev uses a 24px salmon header.
- [ ] See all Links (grouped by date): Cards: final cards are about 150px tall with the title and "Thu 7:00 PM · Los Angeles" over the image, plus a heart (top-right white circle) and a THU tag. Dev cards are full-width squares with the title below and "0 going".
- [ ] All Links (dark, full-screen flyer list): Final "All Links" is a dark-mode list grouped by date with a big flyer card + "Get tickets starting at free" white pill and a floating Map pill. The closest dev screen is the "See more" list (shown), which is also dark. Match the final card: title 15px/700 white, organizer + date 12px grey, share and save icons right.

## menu (no route)
Dev: diff/dev_menu_light.png
- [ ] Menu (hamburger): UPDATED Dec 14. Final rows: My Tickets, Hosting tools, Help & Tutorials, Settings, Book a venue (last row). Then a full-width "Get a badge" grey card with a light orange border, then the Theme switch (Light / Dark / Auto, selected = white pill). No dot on Help.
- [ ] Menu (hamburger): Dev: Switch Profile, Need help, Tickets, Rewards, Hosting tools, Settings, Theme segmented, Log out.
- [ ] Menu (hamburger): Remove "Switch Profile", "Rewards" and "Log out" (Log out lives in Settings).
- [ ] Menu (hamburger): Add "Help & Tutorials" (opens the help sheet), "Book a venue" (opens Discover > Venues) and the "Get a badge" card (opens the badge sheet).
- [ ] Menu (hamburger): Profile row shows the avatar photo + name + @handle with a chevron.
- [ ] Menu (hamburger): Sheet: radius 28px top corners, padding 12px 20px 34px. Grab handle 40x5px #D5D5DA.
- [ ] Menu (hamburger): Scrim with a blurred backdrop. Dev uses a flat dark dim with no blur.
- [ ] Menu (hamburger): Open animation: translateY(100%) to 0 over .24s ease-out.
- [ ] Menu (hamburger): Rows sit in one rounded group card with icon tiles. Dev uses separator lines on white.
- [ ] Help & Tutorials sheet (NEW Dec 14): Final: a menu row "Help & Tutorials" opens a sheet with a back arrow to the menu, title "Help & Tutorials", sub "Tap one and we take you there."
- [ ] Help & Tutorials sheet (NEW Dec 14): Five rows, each replaying a tutorial (JLtour h_<key>): Tour of Home / How the Feed works / How Discover works / How do I post a story? / How do I book a venue? / Where are my tickets?
- [ ] Help & Tutorials sheet (NEW Dec 14): No "Updates vs Chat" and no "Who sees my post". Bottom line: "Still need help? Message the JL Team" (the link in orange).
- [ ] Help & Tutorials sheet (NEW Dec 14): Dev: none of this exists. Dev only has a "Need help" row that opens support chat.
- [ ] Get a badge + phone-share consent (NEW Dec 14): Final: the "Get a badge" card (in the menu and the Edit profile row) opens a sheet "Get a badge" ("Badges let people know you're tapped in. Apply for one or both."). It has a Plug card (blue check) and a Creator card (orange star), each with an orange Apply pill.
- [ ] Get a badge + phone-share consent (NEW Dec 14): Apply opens a consent sheet: share your phone number with the JL Team so they can text you about the application. "Share my number and apply" / "Not now". The application is only sent after agreeing.
- [ ] Get a badge + phone-share consent (NEW Dec 14): Dev: no badge apply flow at all.
- [ ] Icon set (dev vs final): Final uses ONE custom icon set: 47 icons on a 24x24 grid, stroke-width 2 (2.2 to 2.6 on small sizes), round caps and joins, no fills. Names: back, bank, bell, cal, cam, card, chat, check, check2, chev, clock, dots, edit, feed, flag, flip, gear, globe, heart, help, link, lock, mail, megaphone, menu, mic, music, pause, phone, photo, pin, plus, poll, qr, repeat, save, search, send, share, sliders, spark, ticket, tools, users, venue, wallet, x.
- [ ] Icon set (dev vs final): Dev mixes SF Symbols and custom glyphs at different weights. Examples: envelope instead of chat, a thin 1.5px star for Memberships, a heart for Saved and liked (final uses save/bookmark), a check for Get verified (final uses check2 in a tile), and a grid for Hosting tools (final uses tools).
- [ ] Icon set (dev vs final): Menu and settings rows: final puts each icon (20 to 22px, #A5391C) inside a 34px peach (#F6DED3) rounded tile. Dev shows bare icons.
- [ ] Icon set (dev vs final): Tab bar: final is home, feed, orange + (56x40 pill #A5391C), search, and the user avatar (28px circle). Dev uses a generic person icon for profile.
- [ ] Icon set (dev vs final): Chevrons: final is 18px, #B8B8BE, stroke 2.2. Dev chevrons are darker grey and thinner.
- [ ] Settings: Structure matches: Saved and liked, Location, Memberships, Notifications, Account and privacy, then Theme, then Log out.
- [ ] Settings: Remove "Admin panel" from the user settings screen. Final has no admin entry here.
- [ ] Settings: Make "Need help? Message the JL Team" one small centered line (13px, link 700 #A5391C) above the list. In dev it is a full-width bold row with a chevron.
- [ ] Settings: The Location row subtitle should show the neighborhood ("Location · Inglewood" inline in final), not "Southern California".
- [ ] Settings: Rows in final are about 15px/500 with tinted icon tiles, and the group card radius is about 18px. Dev rows are 17px with bare outline icons.
- [ ] Settings: Theme control: a compact right-aligned pill (Light / Dark / Auto, active #A5391C) next to the "Theme" label, centered. Dev uses a full-width grey segmented bar.
- [ ] Settings: Log out is centered grey 13px under Theme. Dev puts it right-aligned on the Admin panel line.
- [ ] Area picker sheet: Final is "Find your people", with the sub "Community and location go hand in hand. Pick your area or school." Dev is "Choose an area".
- [ ] Area picker sheet: Final has one search ("Type an area or college"), quick chips (Hyde Park, LMU with a cap emoji, View Park), and a live map with the current pin and an "Inglewood - See what's going on around here" card. Dev has a list: Near me, Southern California, Current, Popular areas, Everywhere, Los Angeles County (142 cities), All areas.
- [ ] Area picker sheet: Area granularity: final is neighborhood/college level (Inglewood). Dev defaults to city level (Los Angeles). Defaults need to be neighborhood.
- [ ] Area picker sheet: Remove "Everywhere" and county drill-down from the main sheet.
- [ ] Area picker sheet: Title 18px/700, sub 13px grey. The search field is white with a 1px light border, radius about 16px.
- [ ] Area picker sheet: Chips: white, radius 14px, 13px/600.

## stories (no route)
Dev: diff/dev_stories_light.png
- [ ] Story flow (picker, camera, editor, text styles, share, viewer): Dev story creation is primitive. Tapping "+" on Your story only reached a plain-text "Use your camera" explainer, then the iOS camera prompt. There is no in-app picker, no editor, no text tool, no stickers and no share step to compare. I did not grant camera access on the simulator.
- [ ] Story flow (picker, camera, editor, text styles, share, viewer): Final flow, in order: (1) New story picker: full-bleed preview, "Recents v" + "Select", camera tile, 4-column grid, red "Next". (2) Camera: full-screen, white 64px shutter, flip, gallery thumb, X, flash. (3) Editor: photo with a radius of 26px on the bottom corners, back arrow, a top gradient (black 42% to 0 over 140px), draggable place sticker (white, #A5391C 14px/700 uppercase, radius 9px, pin icon), song sticker, and "Where you at?" (translucent white 8% pill) + "Your story" (white pill, avatar, orange 40px send circle) at the bottom. (4) Text tool: tap the photo for "Done" (17px/700 white) plus 5 caption styles and colors. (5) Share sheet and audience. (6) Upload bar on the feed. (7) Viewer.
- [ ] Story flow (picker, camera, editor, text styles, share, viewer): Caption styles in the final (JLcapStyles), which must be the exact set: Serif = Georgia italic 700 26px white; Orange = system 800 24px #F2A93B; Type = Courier New 700 21px white; Strong = Arial Black 900 24px uppercase, -0.3px tracking; Clean = system 700 24px white. All use text-shadow 0 1px 10px rgba(0,0,0,.5).
- [ ] Story flow (picker, camera, editor, text styles, share, viewer): Dev viewer is a different paradigm (see the story row): it must be rebuilt to the final viewer.
- [ ] Story viewer: Dev story viewer is a TikTok-style viewer (right-side like 998 / comment 65 / repost / share column, caption overlay, "0 views" + "Share photo" pills, three-dot + X, "Everyone" audience label). Final story viewer: segmented progress bar at the top, poster name + time top-left, X top-right, full-bleed media, an attached Link card (flyer thumb, title, date, orange "View"), and a bottom bar with a "Send message" field, a heart and a share arrow.
- [ ] Story viewer: Remove the right-side engagement column, the "0 views" and "Share photo" pills and the audience label from the viewer.
- [ ] Story viewer: Linked community/Link pill: dev shows a white "San Diego Early Lane Swim" pill mid-screen. Final shows the attached Link as a card above the reply bar.
- [ ] New story (picker): Same as New post picker with "New story" title. Not opened in dev.
- [ ] Story camera: Full-screen camera, white shutter, flip, gallery thumb. Not opened in dev.
- [ ] Story editor: Full-bleed photo, "Where you at?" and "Your story >" pills. Not opened in dev.

## compose (no route)
Dev: diff/dev_compose_light.png
- [ ] New post composer: REMOVE the AI sparkle button from the dev compose tool row. Final tools are: photo, link, list/poll, "Boost" pill, "Inglewood" location pill. Dev tools are photo, link, poll and a sparkle (AI) icon. The sparkle must go.
- [ ] New post composer: Dev has a "Promoting an event?" toggle. It is not in the final. Remove it. Final handles promotion with the orange "Boost" pill in the tool row.
- [ ] New post composer: Final adds a location pill ("Inglewood" with pin) in the tool row. Missing in dev.
- [ ] New post composer: Tool buttons: final uses small 28px pills/icons inline on a light row, with the Boost and location pills labeled. Dev uses 64px grey circles.
- [ ] New post composer: Audience control "Everyone on JoinLinks v" exists in both. Final is a compact 13px/600 pill. Dev is a full-width grey bar at 17px.
- [ ] New post composer: Avatar: final shows the user photo. Dev shows a purple initial circle (T on #EFE7FB). No purple anywhere; use photo or brand fallback.
- [ ] Post detail: Dev post detail adds a "Southern California" location chip and a full-width grey "View my comment stats" button above the post. Neither is in the final. Remove both.
- [ ] Post detail: Final: author row (avatar 44px, name 16px/600 with badge, "@erinwilson 12/3/2026 8pm"), body 16px, then like 4 / comment 2 / repost / share. Dev has no repost icon and no handle/date line.
- [ ] Post detail: Replies: final shows threaded reply cards (avatar, name, date, "@Erin Wilson" orange mention, like / reply / repost / share) with "View 2 more replies". Dev shows "Be the first to comment".
- [ ] Post detail: Composer: final is one pill "Reply to @erinwilson" with your avatar. Dev shows an emoji reaction row (8 emoji), a bordered input and a separate disabled "Post" button. Remove the emoji row and the separate Post button.

## app icon/dark mode (global)
Dev: diff/dev_app_light.png
- [ ] App icon + name: Home-screen name: dev reads "JL Social Dev" (a second "JoinLinks Local" icon and a blank "SocialMobileIO..." icon are also installed). Final name is "JoinLinks".
- [ ] App icon + name: Icon: final mark fills about 58% of the icon height with a bolder stroke on solid #A5391C. Dev mark is small and thin (about 40% of the height) on a darker rust background.
- [ ] App icon + name: Export all iOS sizes from app-icon-v3-big.png. No transparency, no rounded corners baked in.
- [ ] Dark mode (NEW Dec 14): Theme: Light / Dark / Auto. Auto follows the phone. The selected option is a white pill.
- [ ] Dark mode (NEW Dec 14): Every unselected pill/chip in dark has a fill AND a border (never a bare outline). Orange text in dark is the light orange; the brand orange is mellow (#C2542D), with no glow.
- [ ] Dark mode (NEW Dec 14): Dev: dark mode not checked (switching it needs a system or account setting change). Matt: audit every chip and pill against this rule.
- [ ] Dark mode (NEW Dec 14): Dark captures: final_dk_v_* (tour, help, badge, sign-in sheet).
