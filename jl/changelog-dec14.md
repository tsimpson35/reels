# JoinLinks V3 implementation spec (Dec 14 2026)

Dev build e1a88d8 vs final design `v3-final-local.html`. Image paths are relative to this file (all in `ba/`).

Rules: Part 1 (Dec 14) wins on any conflict with Part 2. P1 = before beta, P2 = soon after, P3 = polish. Fonts: Poppins. Brand orange #A5391C (dark-mode text #F0875F). Badge red #E0344B. Peach tile #F6DED3.

## Part 1: Dec 14 changes (win on conflicts)

### 1.1 Welcome / sign-in [P1]

- Screen: Onboarding screen 0 (welcome)
- Current dev: `ba/dev_lo_welcome.png`
- Target images: `ba/cl14_welcome.png`

Acceptance criteria:

- [ ] Headline and "Continue with phone" button sit higher on the screen than before.
- [ ] Text link "Sign in another way" sits directly under "Continue with phone".
- [ ] Tapping "Sign in another way" opens the Sign-in-another-way sheet (next row).
- [ ] All sign-in methods use one-time codes. No password fields anywhere.


### 1.2 Sign in another way sheet [P1]

- Screen: Bottom sheet over welcome
- Current dev: not in dev build
- Target images: `ba/cl14_signin_sheet.png`

Acceptance criteria:

- [ ] Title "Sign in another way", subtitle "Pick what you used last time."
- [ ] Order: Continue with Apple, Continue with Google, Continue with email.
- [ ] Apple button: black fill, white text. Google and email: white fill, outlined.
- [ ] Footnote: "No passwords, ever. We text or email you a code."


### 1.3 Onboarding: profile photo required [P1]

- Screen: "Who's linking up?" screen
- Current dev: `ba/dev_signup_1.png`
- Target images: `ba/cl14_ob2_req.png`

Acceptance criteria:

- [ ] Profile photo is required.
- [ ] Subtext under photo: "Required. Takes 2 secs"
- [ ] Tapping Continue without a photo shows toast "Add a profile photo to keep going" and does not advance.


### 1.4 Onboarding: vibe chips [P1]

- Screen: "What's your vibe?" screen
- Current dev: not in dev build
- Target images: `ba/cl14_ob3.png`

Acceptance criteria:

- [ ] All 31 interest chips fit on one screen with the button visible underneath, no scrolling (smaller chips).
- [ ] Chip order: Basketball, Pickleball, Run Club, Volleyball, Soccer, Tennis, Golf, Hiking, Fitness, Yoga, Skating, Football, Day Parties, Hip Hop, R&B, Afrobeats, House Music, Jazz, Brunch, Game Night, Karaoke, Comedy, Trivia, Line Dancing, Book Club, Faith, Networking, Art, Food, Dating, Volunteering.
- [ ] Button label before a pick: "Pick at least one".


### 1.5 Onboarding: about you [P1]

- Screen: "A little about you" screen
- Current dev: not in dev build
- Target images: `ba/cl14_ob4.png`

Acceptance criteria:

- [ ] Subtitle exactly: "Helps us find you your people."
- [ ] Fields: Birthday, Gender, Race and ethnicity. Button: "Show me what's happening".


### 1.6 Home tour (first run, 6 steps) [P1]

- Screen: Home, first launch
- Current dev: `ba/dev_home.png`
- Target images: `ba/cl14_home1.png`, `ba/cl14_home2.png`, `ba/cl14_home3.png`, `ba/cl14_home4.png`, `ba/cl14_home5.png`, `ba/cl14_home6.png`, `ba/cl14_dkhome1.png`

Acceptance criteria:

- [ ] Step 1 "See who's down": highlights the "What's going on in <area>" cards.
- [ ] Step 2 "Change where you're at": highlights the area/college picker.
- [ ] Step 3 "Join a group chat to keep up": highlights the group chats section.
- [ ] Step 4 "Discover": highlights the Discover bottom tab. Body: "Find out what Links, communities and venues are happening near you."
- [ ] Step 5 "Make something": highlights the + button.
- [ ] Step 6 "Messages and notifications": highlights the inbox icon. Last button reads "Got it".
- [ ] Removed steps: "What you're going to", Feed, Find a venue.
- [ ] Light mode card: white (#FFFFFF) card, dark text, dark "Next →" pill.
- [ ] Dark mode card: dark glass card, white "Next →" pill (last image).
- [ ] Progress dashes (active dash wider) instead of "1 OF 6". Round back arrow from step 2. "Skip" top right on every step except the last.


### 1.7 Feed tour (2 steps) [P1]

- Screen: Feed, first visit
- Current dev: `ba/dev_feed.png`
- Target images: `ba/cl14_feed1.png`, `ba/cl14_feed2.png`

Acceptance criteria:

- [ ] Step 1 "Post a story": highlights Your story.
- [ ] Step 2 "Tap in ASAP": highlights the prompt chips. Body starts "Here are some easy prompts to tap you in..."
- [ ] No other Feed steps.


### 1.8 Discover tour (5 steps) [P1]

- Screen: Discover, first visit
- Current dev: `ba/dev_disc_links.png`
- Target images: `ba/cl14_disc1.png`, `ba/cl14_disc2.png`, `ba/cl14_disc3.png`, `ba/cl14_disc4.png`, `ba/cl14_disc5.png`

Acceptance criteria:

- [ ] Order: Links tab, Communities tab, Venues tab, Search anything, See more.
- [ ] Each tab step highlights only that one tab pill.
- [ ] No Save tip.
- [ ] No tour on Communities tab content, Venues tab content, or a venue page.


### 1.9 Profile tour (2 steps) [P1]

- Screen: Own profile, first visit
- Current dev: `ba/dev_profile.png`
- Target images: `ba/cl14_prof1.png`, `ba/cl14_prof2.png`

Acceptance criteria:

- [ ] Step 1 "Make it yours" (Edit profile). Step 2 "Your communities".
- [ ] No Settings tip.
- [ ] No tutorials on Create a Link or Create a Community.


### 1.10 Menu (profile drawer) [P1]

- Screen: Drawer from the top-left menu icon
- Current dev: `ba/dev_menu.png`
- Target images: `ba/cl14_menu.png`, `ba/cl14_dk_menu.png`

Acceptance criteria:

- [ ] Line under profile header: "Need help? Message the JL Team".
- [ ] Rows in order: My Tickets, Hosting tools, Help & Tutorials, Settings, Book a venue (last row).
- [ ] No dot/badge on Help & Tutorials.
- [ ] "Get a badge" card: full width, grey fill, light orange border, grey subtitle "Free tickets, get featured, monetize", grey chevron.
- [ ] Theme switch: Light / Dark / Auto. Selected = white pill, dark text (no orange). Auto follows the phone setting.


### 1.11 Help & Tutorials [P1]

- Screen: Opened from menu row (renamed from "Help & how-to")
- Current dev: not in dev build
- Target images: `ba/cl14_help.png`

Acceptance criteria:

- [ ] Title "Help & Tutorials", subtitle "Tap one and we take you there." Back arrow returns to the menu.
- [ ] Exactly 6 items in order: Tour of Home, How the Feed works, How Discover works, How do I post a story?, How do I book a venue?, Where are my tickets?
- [ ] Each item navigates to its screen and replays that tutorial.
- [ ] Removed: How do I make a Link, How do I start a community, What is Updates vs Chat, Who sees my post, Set up your profile.
- [ ] Bottom: "Still need help? Message the JL Team" as a text link, not a big button.


### 1.12 Get a badge + consent [P1]

- Screen: Menu > Get a badge > Apply
- Current dev: not in dev build
- Target images: `ba/cl14_badge.png`, `ba/cl14_badge_consent.png`

Acceptance criteria:

- [ ] Badge sheet lists Plug and Creator, each with Apply.
- [ ] Apply opens consent first, title "Apply for <Badge>".
- [ ] Consent copy: "To apply, you agree to share your phone number with the JL Team so we can text you about your application. We never share it with anyone else."
- [ ] Buttons: "Share my number and apply" (primary), "Not now" (secondary, closes).
- [ ] After apply, toast: "<Badge> application sent. We'll text you soon."


### 1.13 Dark mode pills and contrast [P1]

- Screen: All screens, dark theme
- Current dev: not in dev build
- Target images: `ba/cl14_dk_discover.png`, `ba/cl14_dk_feed.png`

Acceptance criteria:

- [ ] Every unselected pill, chip, search bar, input and soft button: fill #2E2724 plus 1px light border.
- [ ] Selected pills stay orange.
- [ ] Orange text in dark mode: #F0875F.
- [ ] No light surfaces in dark mode (reply bar, home cards, feed labels included).


## Part 2: Brand, launch and app icon

### 2.1 App icon + name [P1]

- Note: Dev frame is the simulator home screen. The camera permission prompt from the dev app was left unanswered on screen.
- Note: Final spec checklist: not available for this frame.
- Dev build: `ba/dev_appicon.png`
- Figma: Not capturednot in Figma
- Final design (Dec 14 capture): `ba/target_app_icon.png`

Changes (current dev -> target):

- [ ] Home-screen name: dev reads "JL Social Dev" (a second "JoinLinks Local" icon and a blank "SocialMobileIO..." icon are also installed). Final name is "JoinLinks".
- [ ] Icon (supersedes the 58% note): use the exact mark from the installed "JoinLinks Local" build, file ba/target_app_icon.png (1024x1024, source ~/Code/joinlinks-ios-commnotif/apps/social-mobile-ios/Assets.xcassets/AppIcon.appiconset/1024.png). White (#FFFFFF) thick JL mark, centered, about 46% of icon height and 24% of width, on solid #A5391C full bleed.
- [ ] Home-screen name (CFBundleDisplayName): "JoinLinks".
- [ ] Export every iOS AppIcon size from the 1024 master (120, 152, 167, 180, 1024 at minimum). No transparency, no baked-in rounded corners.

Polish later:

- [ ] Export all iOS sizes from app-icon-v3-big.png. No transparency, no rounded corners baked in.

### 2.2 Splash / app launch [P1]

- Note: Captured Dec 14 at 0.8s after relaunch.
- Dev build: `ba/dev_splash.png`
- Figma: `ba/figma_splash.png`
- Final design: `ba/final_splash.png`

Changes (current dev -> target):

- [ ] Dev shows a blank beige screen on cold launch; no splash at all. Final has a photo-mosaic splash: 3-column grid of community photos on dark, JL logo in the middle.
- [ ] Add the logo intro motion: logo scales 0 to 1 with a -25deg to 0 rotation (keyframe jllogo), tiles fade/rise in (jlinUp: opacity 0 to 1, translateY 12px to 0), then hand off to Home.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @26,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] image @189,70 36x36 r 0px fit fill
- [ ] button @208,116 186x39 Poppins 14px/700 #FFFFFF bg #E0344B r 16px pad 9px 14px gap 12px shadow rgba(224, 52, 75, 0.35) 0px 8px 22px 0px anim npdrop 0.45s cubic-bezier(0.2, 0.9, 0.3, 1.2) transition opacity, transform 0.3s, 0.3s
- [ ] "4" @222,125 29x21 Poppins 14px/700 #FFFFFF gap 4px
- [ ] "2" @264,125 28x21 Poppins 14px/700 #FFFFFF gap 4px
- [ ] "33" @304,125 37x21 Poppins 14px/700 #FFFFFF gap 4px
- [ ] "7" @353,125 27x21 Poppins 14px/700 #FFFFFF gap 4px
- [ ] button @346,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "11" @374,67 20x17 Poppins 10px/700 #FFFFFF bg #E0344B r 9px border 2px #FFFFFF pad 0px 4px
- [ ] "My" @28,134 20x20 Poppins 13px/700 #111111
- [ ] button "Links" @52,134 34x20 Poppins 13px/700 #111111
- [ ] button "Communities" @100,134 90x20 Poppins 13px/600 #A8A29E
- [ ] button @28,164 276x68 Poppins 16px/400 #111111 bg #FFFFFF r 20px pad 8px gap 12px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] image @36,172 52x52 r 12px fit cover
- [ ] "Chill by the Pool" @100,175 121x23 Poppins 15px/600 #111111
- [ ] "Sun 2:00 PM" @100,201 121x20 Poppins 13px/400 #6B6B73
- [ ] "Going" @233,183 60x30 Poppins 12px/600 #A5391C bg #F6DED3 r 14px pad 6px 12px
- [ ] button @314,164 302x68 Poppins 16px/400 #111111 bg #FFFFFF r 20px pad 8px gap 12px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] image @322,172 52x52 r 12px fit cover
- [ ] "Rooftop Day Party" @386,175 137x23 Poppins 15px/600 #111111
- [ ] "Sat Dec 5 · 2:00 PM" @386,201 137x20 Poppins 13px/400 #6B6B73
- [ ] "What's going on" @28,252 169x23 Poppins 15px/600 #111111
- [ ] "in the" @155,252 43x22 Poppins 15px/600 #111111
- [ ] button @202,252 123x23 Poppins 15px/700 #A5391C gap 3px
- [ ] "Inland Empire" @202,251 107x23 Poppins 15px/700 #A5391C transition opacity, transform 0.18s, 0.18s
- [ ] @28,285 290x163 bg #FFFFFF r 20px pad 14px gap 10px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] button @42,299 34x34 Poppins 16px/400 #111111
- [ ] image @42,299 34x34 r 50% fit cover
- [ ] "Dee" @86,306 27x20 Poppins 14px/700 #111111
- [ ] "Who's down for tacos in Leimert after work? 🌮" @42,343 262x55 Poppins 15px/600 #111111
- [ ] button @42,407 152x26 Poppins 16px/400 #111111 gap 8px
- [ ] @42,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @44,409 22x22 r 50% fit cover
- [ ] @60,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @62,409 22x22 r 50% fit cover
- [ ] @78,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @80,409 22x22 r 50% fit cover
- [ ] "JenniferL" @112,411 61x18 Poppins 13px/700 #111111
- [ ] "+5" @177,411 17x18 Poppins 13px/400 #8A7F78
- [ ] button @207,411 19x19 Poppins 16px/400 #111111
- [ ] button "4" @240,410 31x20 Poppins 13px/400 #111111 gap 4px
- [ ] button @285,411 19x19 Poppins 16px/400 #111111
- [ ] @330,285 290x163 bg #FFFFFF r 20px pad 14px gap 10px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] button @344,299 34x34 Poppins 16px/400 #111111
- [ ] image @344,299 34x34 r 50% fit cover
- [ ] "Carla" @388,306 40x20 Poppins 14px/700 #111111
- [ ] "Comedy show at the Hollywood Improv Friday. Who's down?" @344,343 262x55 Poppins 15px/600 #111111
- [ ] button @344,407 120x26 Poppins 16px/400 #111111 gap 8px
- [ ] @344,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @346,409 22x22 r 50% fit cover
- [ ] @362,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @364,409 22x22 r 50% fit cover
- [ ] @380,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @382,409 22x22 r 50% fit cover

Polish later:

- [ ] Respect reduce-motion: final disables the mosaic animation under prefers-reduced-motion.
- [ ] Logo color on splash is brand orange on a dark scrim, not the tan header logo.

### 2.3 Launch / splash [P1]

- Dev build: `ba/dev_splash.png`
- Figma: Not capturednot in Figma
- Final design: `ba/final_splash.png`

Changes (current dev -> target):

- [ ] See the Splash row. Dev launches to a blank beige screen.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @26,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] image @189,70 36x36 r 0px fit fill
- [ ] button @208,116 186x39 Poppins 14px/700 #FFFFFF bg #E0344B r 16px pad 9px 14px gap 12px shadow rgba(224, 52, 75, 0.35) 0px 8px 22px 0px anim npdrop 0.45s cubic-bezier(0.2, 0.9, 0.3, 1.2) transition opacity, transform 0.3s, 0.3s
- [ ] "4" @222,125 29x21 Poppins 14px/700 #FFFFFF gap 4px
- [ ] "2" @264,125 28x21 Poppins 14px/700 #FFFFFF gap 4px
- [ ] "33" @304,125 37x21 Poppins 14px/700 #FFFFFF gap 4px
- [ ] "7" @353,125 27x21 Poppins 14px/700 #FFFFFF gap 4px
- [ ] button @346,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "11" @374,67 20x17 Poppins 10px/700 #FFFFFF bg #E0344B r 9px border 2px #FFFFFF pad 0px 4px
- [ ] "My" @28,134 20x20 Poppins 13px/700 #111111
- [ ] button "Links" @52,134 34x20 Poppins 13px/700 #111111
- [ ] button "Communities" @100,134 90x20 Poppins 13px/600 #A8A29E
- [ ] button @28,164 276x68 Poppins 16px/400 #111111 bg #FFFFFF r 20px pad 8px gap 12px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] image @36,172 52x52 r 12px fit cover
- [ ] "Chill by the Pool" @100,175 121x23 Poppins 15px/600 #111111
- [ ] "Sun 2:00 PM" @100,201 121x20 Poppins 13px/400 #6B6B73
- [ ] "Going" @233,183 60x30 Poppins 12px/600 #A5391C bg #F6DED3 r 14px pad 6px 12px
- [ ] button @314,164 302x68 Poppins 16px/400 #111111 bg #FFFFFF r 20px pad 8px gap 12px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] image @322,172 52x52 r 12px fit cover
- [ ] "Rooftop Day Party" @386,175 137x23 Poppins 15px/600 #111111
- [ ] "Sat Dec 5 · 2:00 PM" @386,201 137x20 Poppins 13px/400 #6B6B73
- [ ] "What's going on" @28,252 169x23 Poppins 15px/600 #111111
- [ ] "in the" @155,252 43x22 Poppins 15px/600 #111111
- [ ] button @202,252 123x23 Poppins 15px/700 #A5391C gap 3px
- [ ] "Inland Empire" @202,251 107x23 Poppins 15px/700 #A5391C transition opacity, transform 0.18s, 0.18s
- [ ] @28,285 290x163 bg #FFFFFF r 20px pad 14px gap 10px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] button @42,299 34x34 Poppins 16px/400 #111111
- [ ] image @42,299 34x34 r 50% fit cover
- [ ] "Dee" @86,306 27x20 Poppins 14px/700 #111111
- [ ] "Who's down for tacos in Leimert after work? 🌮" @42,343 262x55 Poppins 15px/600 #111111
- [ ] button @42,407 152x26 Poppins 16px/400 #111111 gap 8px
- [ ] @42,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @44,409 22x22 r 50% fit cover
- [ ] @60,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @62,409 22x22 r 50% fit cover
- [ ] @78,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @80,409 22x22 r 50% fit cover
- [ ] "JenniferL" @112,411 61x18 Poppins 13px/700 #111111
- [ ] "+5" @177,411 17x18 Poppins 13px/400 #8A7F78
- [ ] button @207,411 19x19 Poppins 16px/400 #111111
- [ ] button "4" @240,410 31x20 Poppins 13px/400 #111111 gap 4px
- [ ] button @285,411 19x19 Poppins 16px/400 #111111
- [ ] @330,285 290x163 bg #FFFFFF r 20px pad 14px gap 10px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] button @344,299 34x34 Poppins 16px/400 #111111
- [ ] image @344,299 34x34 r 50% fit cover
- [ ] "Carla" @388,306 40x20 Poppins 14px/700 #111111
- [ ] "Comedy show at the Hollywood Improv Friday. Who's down?" @344,343 262x55 Poppins 15px/600 #111111
- [ ] button @344,407 120x26 Poppins 16px/400 #111111 gap 8px
- [ ] @344,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @346,409 22x22 r 50% fit cover
- [ ] @362,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @364,409 22x22 r 50% fit cover
- [ ] @380,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @382,409 22x22 r 50% fit cover

## Part 3: Sign-in and onboarding

### 3.1 Sign in another way sheet (NEW Dec 14) [P1]

- Note: Dev sheet not reachable (the link did not respond on a fresh install).
- Dev build: `ba/dev_lo_welcome.png`
- Figma: Not capturednot in Figma
- Final design (Dec 14 capture): `ba/cl14_signin_sheet.png`

Changes (current dev -> target):

- [ ] Final: "Sign in another way" opens a bottom sheet titled "Sign in another way", with the sub "Pick what you used last time." Buttons are 54px tall with a 27px radius and Poppins 600 16px: Continue with Apple (black), Continue with Google (white, 1.5px #E3DDD8 border, colored G), Continue with email (white, outlined, mail icon).
- [ ] Footnote 12px #8A817B: "No passwords, ever. We text or email you a code." followed by the Terms line.
- [ ] Dev: the link exists, but on a fresh install it did not open anything after 2 taps. Wire it to this sheet, and use codes only (no password field).

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] @12,12 390x844 bg #0B0A0A
- [ ] image @12,12 390x585 r 0px fit cover
- [ ] image @12,600 194x290 r 0px fit cover
- [ ] image @209,600 194x290 r 0px fit cover
- [ ] image @12,12 390x314 r 0px fit cover
- [ ] image @12,329 194x262 r 0px fit cover
- [ ] image @209,329 194x262 r 0px fit cover
- [ ] image @12,594 390x262 r 0px fit cover
- [ ] image @12,12 390x287 r 0px fit cover
- [ ] image @12,302 194x290 r 0px fit cover
- [ ] image @209,302 194x290 r 0px fit cover
- [ ] image @12,596 390x260 r 0px fit cover
- [ ] image @12,12 390x260 r 0px fit cover
- [ ] image @12,275 194x290 r 0px fit cover
- [ ] image @209,275 194x290 r 0px fit cover
- [ ] image @12,568 390x293 r 0px fit cover
- [ ] @131,88 153x46 bg #0A0A0A@0.62 r 26px border 1px #FFFFFF@0.14 pad 8px 18px 8px 12px gap 8px shadow rgba(0, 0, 0, 0.35) 0px 6px 20px 0px backdrop blur(18px) saturate(1.6)
- [ ] image @144,97 28x28 r 0px fit fill
- [ ] "JoinLinks" @180,97 85x28 Poppins 18px/700 #FFFFFF ls -0.2px
- [ ] @28,66 68x3 bg #FFFFFF@0.35 r 2px
- [ ] @28,66 68x3 bg #FFFFFF r 2px anim wb0 16s linear
- [ ] @101,66 68x3 bg #FFFFFF@0.35 r 2px
- [ ] @101,66 25x3 bg #FFFFFF r 2px anim wb1 16s linear
- [ ] @173,66 68x3 bg #FFFFFF@0.35 r 2px
- [ ] @246,66 68x3 bg #FFFFFF@0.35 r 2px
- [ ] @318,66 68x3 bg #FFFFFF@0.35 r 2px
- [ ] "Find the move." @32,553 350x80 Poppins 38px/700 #FFFFFF ls -0.5px
- [ ] "Or host it." @32,586 181x54 Poppins 38px/700 #F07A3E ls -0.5px
- [ ] "Your people, your plans, all in one place." @32,643 350x23 Poppins 15px/400 #FFFFFF
- [ ] button "Continue with phone" @32,708 350x56 Poppins 16px/600 #FFFFFF bg #A5391C r 28px pad 0px 22px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] button "Sign in another way" @132,776 151x36 Poppins 15px/600 #FFFFFF
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s
- [ ] @12,12 390x844 bg #28160E@0.32 backdrop blur(3px)
- [ ] @12,485 390x371 bg #FFFFFF r 28px 28px 0px 0px pad 12px 20px 34px shadow rgba(0, 0, 0, 0.2) 0px -10px 40px 0px anim jlPop 0.3s cubic-bezier(0.4, 0, 0.2, 1)
- [ ] @187,497 40x5 bg #D5D5DA r 3px
- [ ] "Sign in another way" @36,516 342x33 Poppins 22px/700 #111111 ls -0.3px
- [ ] "Pick what you used last time." @36,554 342x21 Poppins 14px/400 #6B6B73
- [ ] button "Continue with Apple" @36,595 342x54 Poppins 16px/600 #FFFFFF bg #000000 r 27px gap 10px
- [ ] button "Continue with Google" @36,659 342x54 Poppins 16px/600 #111111 bg #FFFFFF r 27px border 1.5px #E3DDD8 gap 10px
- [ ] button "Continue with email" @36,723 342x54 Poppins 16px/600 #111111 bg #FFFFFF r 27px border 1.5px #E3DDD8 gap 10px
- [ ] "No passwords, ever. We text or email you a code. By continui" @36,787 342x35 Poppins 12px/400 #8A817B

### 3.2 Onboarding: profile photo REQUIRED (NEW Dec 14) [P1]

- Note: Dev not reachable.
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design (Dec 14 capture): `ba/cl14_ob2_req.png`

Changes (current dev -> target):

- [ ] Final: on "Who's linking up?", Continue is blocked without a photo. The toast "Add a profile photo to keep going" shows at the top. The subtext under the photo circle reads "Required. Takes 2 secs".
- [ ] Dev: onboarding was not reachable (sign-in is blocked on a fresh install, and sign-out is not allowed). Matt: make the photo required, both server- and client-side.
- [ ] Vibes step: chips are smaller so all 31 fit on one screen with Continue underneath. "A little about you" subtitle is now "Helps us find you your people."

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] @12,12 390x768 bg #F0ECE9 pad 70px 24px 20px gap 18px
- [ ] button @26,82 42x44 Poppins 16px/400 #111111 r 22px
- [ ] @36,144 81x4 bg #A5391C r 2px
- [ ] @123,144 81x4 bg #A5391C r 2px
- [ ] @210,144 81x4 bg #E6E6EA r 2px
- [ ] @297,144 81x4 bg #E6E6EA r 2px
- [ ] "Who's linking up?" @36,172 342x35 Poppins 30px/700 #111111
- [ ] "So your people can find you." @36,225 342x23 Poppins 15px/400 #6B6B73
- [ ] button @151,271 112x112 Poppins 16px/400 #111111 bg #F6DED3 r 56px
- [ ] @229,349 30x30 bg #A5391C r 15px border 3px #F0ECE9
- [ ] "Required. Takes 2 secs" @36,399 342x20 Poppins 13px/400 #8A7F78
- [ ] "YOUR NAME" @36,437 342x34 Poppins 13px/600 #6B6B73 ls 1.3px pad 14px 4px 0px 0px
- [ ] @36,488 342x58 bg #FFFFFF r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] input @53,505 308x25 Poppins 15px/400 #111111 pad 1px 2px
- [ ] "HANDLE" @36,564 342x34 Poppins 13px/600 #6B6B73 ls 1.3px pad 14px 4px 0px 0px
- [ ] @36,616 342x58 bg #FFFFFF r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] "@" @53,630 22x30 Poppins 20px/600 #A5391C
- [ ] input @87,632 262x25 Poppins 15px/400 #111111 pad 1px 2px
- [ ] button "Continue" @36,710 342x50 Poppins 15px/600 #FFFFFF bg #A5391C r 25px pad 0px 22px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] "Add a profile photo to keep going" @71,70 272x43 Poppins 14px/500 #FFFFFF bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 3.3 Logged out: welcome / sign-in entry [P1]

- Note: Dev captured on a fresh install on a second simulator (iPhone 16), so the test session on the iPhone 16 Pro was untouched.
- Dev build: `ba/dev_lo_welcome.png`
- Figma: `ba/figma_splash.png`
- Final design (Dec 14 capture): `ba/cl14_welcome.png`

Changes (current dev -> target):

- [ ] BUG: on a fresh install (iPhone 16 simulator) neither "Continue with phone" nor "Sign in another way" opened anything after 2 taps each. Sign-in is blocked. Confirm on device.
- [ ] Photos: dev cycles generic stock photos (mixed ages and races, including seniors on a bench). Final uses real JoinLinks community photos (young Black adults at actual events). Swap the image set and keep the brand race-neutral in copy only.
- [ ] Layout: dev uses a 3-tile grid (1 wide + 2 square) with hard 2px black seams. Final uses one full-bleed photo with a soft bottom fade to #141211.
- [ ] Sub copy: final reads "Your people, your plans, all in one place." Dev reads "LA's parties, communities and venues, all in one place."
- [ ] UPDATED Dec 14: "Continue with phone" and the "Sign in another way" link now sit higher on the screen. Dev has the same link, so it now MATCHES. Its sheet must be Apple (black), Google and email (white, outlined), with the footnote "No passwords, ever. We text or email you a code." See the sys_altsignin row.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] @12,12 390x844 bg #0B0A0A
- [ ] image @12,12 390x585 r 0px fit cover
- [ ] image @12,600 194x290 r 0px fit cover
- [ ] image @209,600 194x290 r 0px fit cover
- [ ] image @12,12 390x314 r 0px fit cover
- [ ] image @12,329 194x262 r 0px fit cover
- [ ] image @209,329 194x262 r 0px fit cover
- [ ] image @12,594 390x262 r 0px fit cover
- [ ] image @12,12 390x287 r 0px fit cover
- [ ] image @12,302 194x290 r 0px fit cover
- [ ] image @209,302 194x290 r 0px fit cover
- [ ] image @12,596 390x260 r 0px fit cover
- [ ] image @12,12 390x260 r 0px fit cover
- [ ] image @12,275 194x290 r 0px fit cover
- [ ] image @209,275 194x290 r 0px fit cover
- [ ] image @12,568 390x293 r 0px fit cover
- [ ] @131,88 153x46 bg #0A0A0A@0.62 r 26px border 1px #FFFFFF@0.14 pad 8px 18px 8px 12px gap 8px shadow rgba(0, 0, 0, 0.35) 0px 6px 20px 0px backdrop blur(18px) saturate(1.6)
- [ ] image @144,97 28x28 r 0px fit fill
- [ ] "JoinLinks" @180,97 85x28 Poppins 18px/700 #FFFFFF ls -0.2px
- [ ] @28,66 68x3 bg #FFFFFF@0.35 r 2px
- [ ] @28,66 59x3 bg #FFFFFF r 2px anim wb0 16s linear
- [ ] @101,66 68x3 bg #FFFFFF@0.35 r 2px
- [ ] @173,66 68x3 bg #FFFFFF@0.35 r 2px
- [ ] @246,66 68x3 bg #FFFFFF@0.35 r 2px
- [ ] @318,66 68x3 bg #FFFFFF@0.35 r 2px
- [ ] "Find the move." @32,553 350x80 Poppins 38px/700 #FFFFFF ls -0.5px
- [ ] "Or host it." @32,586 181x54 Poppins 38px/700 #F07A3E ls -0.5px
- [ ] "Your people, your plans, all in one place." @32,643 350x23 Poppins 15px/400 #FFFFFF
- [ ] button "Continue with phone" @32,708 350x56 Poppins 16px/600 #FFFFFF bg #A5391C r 28px pad 0px 22px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] button "Sign in another way" @132,776 151x36 Poppins 15px/600 #FFFFFF
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 3.4 Sign in: phone number sheet [P1]

- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_ob_phone.png`

Changes (current dev -> target):

- [ ] Final: bottom sheet over the blurred welcome screen. Title "What's your number?" 20px/700, sub "We'll text you a code. No passwords, ever.", a field with the US flag and +1 on #ECEDF1, the legal line "Hosts of Links you join can text you updates. Reply STOP anytime.", and "Send code" (#A5391C, radius 25).
- [ ] Dev: not reachable (welcome CTAs did not respond). I typed nothing.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] @12,12 390x844 bg #0B0A0A
- [ ] image @12,12 390x585 r 0px fit cover
- [ ] image @12,600 194x290 r 0px fit cover
- [ ] image @209,600 194x290 r 0px fit cover
- [ ] image @12,12 390x314 r 0px fit cover
- [ ] image @12,329 194x262 r 0px fit cover
- [ ] image @209,329 194x262 r 0px fit cover
- [ ] image @12,594 390x262 r 0px fit cover
- [ ] image @12,12 390x287 r 0px fit cover
- [ ] image @12,302 194x290 r 0px fit cover
- [ ] image @209,302 194x290 r 0px fit cover
- [ ] image @12,596 390x260 r 0px fit cover
- [ ] image @12,12 390x260 r 0px fit cover
- [ ] image @12,275 194x290 r 0px fit cover
- [ ] image @209,275 194x290 r 0px fit cover
- [ ] image @12,568 390x293 r 0px fit cover
- [ ] @131,88 153x46 bg #0A0A0A@0.62 r 26px border 1px #FFFFFF@0.14 pad 8px 18px 8px 12px gap 8px shadow rgba(0, 0, 0, 0.35) 0px 6px 20px 0px backdrop blur(18px) saturate(1.6)
- [ ] image @144,97 28x28 r 0px fit fill
- [ ] "JoinLinks" @180,97 85x28 Poppins 18px/700 #FFFFFF ls -0.2px
- [ ] @28,66 68x3 bg #FFFFFF@0.35 r 2px
- [ ] @28,66 68x3 bg #FFFFFF r 2px anim wb0 16s linear
- [ ] @101,66 68x3 bg #FFFFFF@0.35 r 2px
- [ ] @101,66 39x3 bg #FFFFFF r 2px anim wb1 16s linear
- [ ] @173,66 68x3 bg #FFFFFF@0.35 r 2px
- [ ] @246,66 68x3 bg #FFFFFF@0.35 r 2px
- [ ] @318,66 68x3 bg #FFFFFF@0.35 r 2px
- [ ] "Find the move." @32,553 350x80 Poppins 38px/700 #FFFFFF ls -0.5px
- [ ] "Or host it." @32,586 181x54 Poppins 38px/700 #F07A3E ls -0.5px
- [ ] "Your people, your plans, all in one place." @32,643 350x23 Poppins 15px/400 #FFFFFF
- [ ] button "Continue with phone" @32,708 350x56 Poppins 16px/600 #FFFFFF bg #A5391C r 28px pad 0px 22px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] button "Sign in another way" @132,776 151x36 Poppins 15px/600 #FFFFFF
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s
- [ ] @12,12 390x844 bg #28160E@0.32 backdrop blur(3px)
- [ ] @12,563 390x293 bg #FFFFFF r 28px 28px 0px 0px pad 12px 20px 34px shadow rgba(0, 0, 0, 0.2) 0px -10px 40px 0px anim jlPop 0.3s cubic-bezier(0.4, 0, 0.2, 1)
- [ ] @187,575 40x5 bg #D5D5DA r 3px
- [ ] "What's your number?" @32,590 350x30 Poppins 20px/700 #111111
- [ ] "We'll text you a code. No passwords, ever." @32,624 350x20 Poppins 13px/400 #6B6B73
- [ ] @32,657 350x58 bg #ECEDF1 r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] "🇺🇸 +1" @49,675 34x23 Poppins 15px/600 #6B6B73
- [ ] input @95,674 270x25 Poppins 15px/400 #111111 pad 1px 2px
- [ ] "Hosts of Links you join can text you updates. Reply STOP any" @36,725 342x35 Poppins 12px/400 #6B6B73
- [ ] button "Send code" @32,772 350x50 Poppins 15px/600 #FFFFFF bg #A5391C r 25px pad 0px 22px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s

### 3.5 Sign in: code entry (OTP) [P1]

- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_ob1.png`

Changes (current dev -> target):

- [ ] Final: back arrow, 4-segment progress (segment 1 #A5391C, rest #E6E6EA, 4px tall, radius 2), "Enter the code" 22px/800, "Six little numbers and you are in.", 6 boxes 58px tall (radius 16, 1px #DDD6D0 border, white), "Resend code" in orange. Prototype-only test banner in red; do not ship it.
- [ ] Dev: not reached.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] @12,12 390x724 bg #F0ECE9 pad 70px 24px 20px gap 18px
- [ ] button @26,82 42x44 Poppins 16px/400 #111111 r 22px
- [ ] @36,144 81x4 bg #A5391C r 2px
- [ ] @123,144 81x4 bg #E6E6EA r 2px
- [ ] @210,144 81x4 bg #E6E6EA r 2px
- [ ] @297,144 81x4 bg #E6E6EA r 2px
- [ ] "Enter the code" @36,172 342x35 Poppins 30px/700 #111111
- [ ] "Six little numbers and you are in." @36,225 342x23 Poppins 15px/400 #6B6B73
- [ ] "No text is coming. Type any 6 numbers to keep going." @57,269 320x36 Poppins 13px/400 #8A4A2E
- [ ] "This is a test version." @57,269 138x18 Poppins 13px/700 #8A4A2E
- [ ] input @36,335 50x58 Poppins 24px/700 #111111 bg #FFFFFF r 16px border 1px #DDD6D0 pad 1px 2px shadow rgba(0, 0, 0, 0.04) 0px 2px 10px 0px
- [ ] input @94,335 50x58 Poppins 24px/700 #111111 bg #FFFFFF r 16px border 1px #DDD6D0 pad 1px 2px shadow rgba(0, 0, 0, 0.04) 0px 2px 10px 0px
- [ ] input @153,335 50x58 Poppins 24px/700 #111111 bg #FFFFFF r 16px border 1px #DDD6D0 pad 1px 2px shadow rgba(0, 0, 0, 0.04) 0px 2px 10px 0px
- [ ] input @211,335 50x58 Poppins 24px/700 #111111 bg #FFFFFF r 16px border 1px #DDD6D0 pad 1px 2px shadow rgba(0, 0, 0, 0.04) 0px 2px 10px 0px
- [ ] input @269,335 50x58 Poppins 24px/700 #111111 bg #FFFFFF r 16px border 1px #DDD6D0 pad 1px 2px shadow rgba(0, 0, 0, 0.04) 0px 2px 10px 0px
- [ ] input @328,335 50x58 Poppins 24px/700 #111111 bg #FFFFFF r 16px border 1px #DDD6D0 pad 1px 2px shadow rgba(0, 0, 0, 0.04) 0px 2px 10px 0px
- [ ] button "Resend code" @36,411 342x21 Poppins 14px/600 #A5391C
- [ ] "Prototype: any 6 digits. (310) 555-0123 signs in as Terence;" @36,677 342x39 Poppins 13px/400 #6B6B73
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 3.6 Onboarding: name + handle + photo [P1]

- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_ob2.png`

Changes (current dev -> target):

- [ ] Final: progress 2/4, "Who's linking up?", "So your people can find you.", a peach photo circle with an orange + badge ("Takes 2 secs and is worth it"), YOUR NAME and HANDLE (@) fields, Continue.
- [ ] Dev: not reached.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] @12,12 390x768 bg #F0ECE9 pad 70px 24px 20px gap 18px
- [ ] button @26,82 42x44 Poppins 16px/400 #111111 r 22px
- [ ] @36,144 81x4 bg #A5391C r 2px
- [ ] @123,144 81x4 bg #A5391C r 2px
- [ ] @210,144 81x4 bg #E6E6EA r 2px
- [ ] @297,144 81x4 bg #E6E6EA r 2px
- [ ] "Who's linking up?" @36,172 342x35 Poppins 30px/700 #111111
- [ ] "So your people can find you." @36,225 342x23 Poppins 15px/400 #6B6B73
- [ ] button @151,271 112x112 Poppins 16px/400 #111111 bg #F6DED3 r 56px
- [ ] @229,349 30x30 bg #A5391C r 15px border 3px #F0ECE9
- [ ] "Required. Takes 2 secs" @36,399 342x20 Poppins 13px/400 #8A7F78
- [ ] "YOUR NAME" @36,437 342x34 Poppins 13px/600 #6B6B73 ls 1.3px pad 14px 4px 0px 0px
- [ ] @36,488 342x58 bg #FFFFFF r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] input @53,505 308x25 Poppins 15px/400 #111111 pad 1px 2px
- [ ] "HANDLE" @36,564 342x34 Poppins 13px/600 #6B6B73 ls 1.3px pad 14px 4px 0px 0px
- [ ] @36,616 342x58 bg #FFFFFF r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] "@" @53,630 22x30 Poppins 20px/600 #A5391C
- [ ] input @87,632 262x25 Poppins 15px/400 #111111 pad 1px 2px
- [ ] button "Continue" @36,710 342x50 Poppins 15px/600 #FFFFFF bg #A5391C r 25px pad 0px 22px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 3.7 Onboarding: vibes (interests) [P1]

- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design (Dec 14 capture): `ba/cl14_ob3.png`

Changes (current dev -> target):

- [ ] Final: progress 3/4, "What's your vibe?", "Pick a few and we will line up your feed.", about 30 chips in a 3-column wrap (Basketball, Pickleball, Run Club... Dating, Volunteering).
- [ ] Dev: not reached.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] @12,12 390x724 bg #F0ECE9 pad 70px 24px 20px gap 18px
- [ ] button @26,82 42x44 Poppins 16px/400 #111111 r 22px
- [ ] @36,144 81x4 bg #A5391C r 2px
- [ ] @123,144 81x4 bg #A5391C r 2px
- [ ] @210,144 81x4 bg #A5391C r 2px
- [ ] @297,144 81x4 bg #E6E6EA r 2px
- [ ] "What's your vibe?" @36,172 342x35 Poppins 30px/700 #111111
- [ ] "Pick a few and we will line up your feed." @36,225 342x23 Poppins 15px/400 #6B6B73
- [ ] button "Basketball" @36,265 93x34 Poppins 13px/500 #111111 bg #ECEDF1 r 24px pad 7px 12px
- [ ] button "Pickleball" @136,265 86x34 Poppins 13px/500 #111111 bg #ECEDF1 r 24px pad 7px 12px
- [ ] button "Run Club" @229,265 83x34 Poppins 13px/500 #111111 bg #ECEDF1 r 24px pad 7px 12px
- [ ] button "Volleyball" @36,306 88x34 Poppins 13px/500 #111111 bg #ECEDF1 r 24px pad 7px 12px
- [ ] button "Soccer" @131,306 69x34 Poppins 13px/500 #111111 bg #ECEDF1 r 24px pad 7px 12px
- [ ] button "Tennis" @207,306 67x34 Poppins 13px/500 #111111 bg #ECEDF1 r 24px pad 7px 12px
- [ ] button "Golf" @281,306 50x34 Poppins 13px/500 #111111 bg #ECEDF1 r 24px pad 7px 12px
- [ ] button "Hiking" @36,346 64x34 Poppins 13px/500 #111111 bg #ECEDF1 r 24px pad 7px 12px
- [ ] button "Fitness" @107,346 69x34 Poppins 13px/500 #111111 bg #ECEDF1 r 24px pad 7px 12px
- [ ] button "Yoga" @184,346 58x34 Poppins 13px/500 #111111 bg #ECEDF1 r 24px pad 7px 12px
- [ ] button "Skating" @249,346 73x34 Poppins 13px/500 #111111 bg #ECEDF1 r 24px pad 7px 12px
- [ ] button "Football" @36,387 77x34 Poppins 13px/500 #111111 bg #ECEDF1 r 24px pad 7px 12px
- [ ] button "Day Parties" @120,387 98x34 Poppins 13px/500 #111111 bg #ECEDF1 r 24px pad 7px 12px
- [ ] button "Hip Hop" @224,387 75x34 Poppins 13px/500 #111111 bg #ECEDF1 r 24px pad 7px 12px
- [ ] button "R&B" @306,387 50x34 Poppins 13px/500 #111111 bg #ECEDF1 r 24px pad 7px 12px
- [ ] button "Afrobeats" @36,427 88x34 Poppins 13px/500 #111111 bg #ECEDF1 r 24px pad 7px 12px
- [ ] button "House Music" @131,427 106x34 Poppins 13px/500 #111111 bg #ECEDF1 r 24px pad 7px 12px
- [ ] button "Jazz" @244,427 52x34 Poppins 13px/500 #111111 bg #ECEDF1 r 24px pad 7px 12px
- [ ] button "Brunch" @304,427 70x34 Poppins 13px/500 #111111 bg #ECEDF1 r 24px pad 7px 12px
- [ ] button "Game Night" @36,468 103x34 Poppins 13px/500 #111111 bg #ECEDF1 r 24px pad 7px 12px
- [ ] button "Karaoke" @146,468 78x34 Poppins 13px/500 #111111 bg #ECEDF1 r 24px pad 7px 12px
- [ ] button "Comedy" @231,468 80x34 Poppins 13px/500 #111111 bg #ECEDF1 r 24px pad 7px 12px
- [ ] button "Trivia" @318,468 59x34 Poppins 13px/500 #111111 bg #ECEDF1 r 24px pad 7px 12px
- [ ] button "Line Dancing" @36,508 108x34 Poppins 13px/500 #111111 bg #ECEDF1 r 24px pad 7px 12px
- [ ] button "Book Club" @151,508 90x34 Poppins 13px/500 #111111 bg #ECEDF1 r 24px pad 7px 12px
- [ ] button "Faith" @248,508 56x34 Poppins 13px/500 #111111 bg #ECEDF1 r 24px pad 7px 12px
- [ ] button "Networking" @36,549 98x34 Poppins 13px/500 #111111 bg #ECEDF1 r 24px pad 7px 12px
- [ ] button "Art" @141,549 43x34 Poppins 13px/500 #111111 bg #ECEDF1 r 24px pad 7px 12px
- [ ] button "Food" @191,549 56x34 Poppins 13px/500 #111111 bg #ECEDF1 r 24px pad 7px 12px
- [ ] button "Dating" @254,549 68x34 Poppins 13px/500 #111111 bg #ECEDF1 r 24px pad 7px 12px
- [ ] button "Volunteering" @36,589 108x34 Poppins 13px/500 #111111 bg #ECEDF1 r 24px pad 7px 12px
- [ ] button "Pick at least one" @36,666 342x50 Poppins 15px/600 #FFFFFF bg #A5391C r 25px pad 0px 22px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 3.8 Onboarding: a little about you [P1]

- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design (Dec 14 capture): `ba/cl14_ob4.png`

Changes (current dev -> target):

- [ ] Final: progress 4/4, "A little about you", "Helps us find moves perfect for you.", Birthday / Gender / Race and ethnicity pickers (white rows, chevron), "Show me what's happening".
- [ ] Dev: not reached.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] @12,12 390x724 bg #F0ECE9 pad 70px 24px 20px gap 18px
- [ ] button @26,82 42x44 Poppins 16px/400 #111111 r 22px
- [ ] @36,144 81x4 bg #A5391C r 2px
- [ ] @123,144 81x4 bg #A5391C r 2px
- [ ] @210,144 81x4 bg #A5391C r 2px
- [ ] @297,144 81x4 bg #A5391C r 2px
- [ ] "A little about you" @36,172 342x35 Poppins 30px/700 #111111
- [ ] "Helps us find you your people." @36,225 342x23 Poppins 15px/400 #6B6B73
- [ ] "BIRTHDAY" @36,287 342x28 Poppins 13px/600 #6B6B73 ls 1.3px pad 0px 4px 8px
- [ ] button @36,315 342x58 Poppins 15px/400 #111111 bg #FFFFFF r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] "Choose" @53,332 282x23 Poppins 15px/400 #9A918B
- [ ] "GENDER" @36,395 342x28 Poppins 13px/600 #6B6B73 ls 1.3px pad 0px 4px 8px
- [ ] button @36,422 342x58 Poppins 15px/400 #111111 bg #FFFFFF r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] "Choose" @53,440 282x23 Poppins 15px/400 #9A918B
- [ ] "RACE AND ETHNICITY" @36,502 342x28 Poppins 13px/600 #6B6B73 ls 1.3px pad 0px 4px 8px
- [ ] button @36,530 342x58 Poppins 15px/400 #111111 bg #FFFFFF r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] "Choose" @53,547 282x23 Poppins 15px/400 #9A918B
- [ ] button "Show me what's happening" @36,666 342x50 Poppins 15px/600 #FFFFFF bg #A5391C r 25px pad 0px 22px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 3.9 Forgot password [P3]

- Note: Final spec checklist: not available for this frame.
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: Not capturednot captured

Changes (current dev -> target):

- [ ] Not applicable. The final is phone + code only ("No passwords, ever."). Remove any password or forgot-password path from dev. "Sign in another way" opens Apple / Google / email, and every option uses a code.

## Part 4: Permissions

### 4.1 Permission: location pre-prompt [P1]

- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_locask.png`

Changes (current dev -> target):

- [ ] Final: bottom sheet (radius 30, #FFFCF9) over a blurred scrim rgba(20,10,5,.45) with blur 6px. 76px gradient circle (#A5391C to #D4703F) with a pin, "Turn on your location", privacy copy ("Only your neighborhood ever shows, never your exact spot."), "Allow while using the app", "Not now", and "Pick a different spot in LA" (orange). Motion: fade .25s, sheet jlup .32s cubic-bezier(.22,.9,.3,1).
- [ ] Dev: no location pre-prompt seen. The test account already has an area set. Show this before the iOS prompt.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @26,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] image @189,70 36x36 r 0px fit fill
- [ ] button @346,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "11" @374,67 20x17 Poppins 10px/700 #FFFFFF bg #E0344B r 9px border 2px #FFFFFF pad 0px 4px
- [ ] "My" @28,134 20x20 Poppins 13px/700 #111111
- [ ] button "Links" @52,134 34x20 Poppins 13px/700 #111111
- [ ] button "Communities" @100,134 90x20 Poppins 13px/600 #A8A29E
- [ ] button @28,164 276x68 Poppins 16px/400 #111111 bg #FFFFFF r 20px pad 8px gap 12px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] image @36,172 52x52 r 12px fit cover
- [ ] "Chill by the Pool" @100,175 121x23 Poppins 15px/600 #111111
- [ ] "Sun 2:00 PM" @100,201 121x20 Poppins 13px/400 #6B6B73
- [ ] "Going" @233,183 60x30 Poppins 12px/600 #A5391C bg #F6DED3 r 14px pad 6px 12px
- [ ] button @314,164 302x68 Poppins 16px/400 #111111 bg #FFFFFF r 20px pad 8px gap 12px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] image @322,172 52x52 r 12px fit cover
- [ ] "Rooftop Day Party" @386,175 137x23 Poppins 15px/600 #111111
- [ ] "Sat Dec 5 · 2:00 PM" @386,201 137x20 Poppins 13px/400 #6B6B73
- [ ] "What's going on" @28,252 141x23 Poppins 15px/600 #111111
- [ ] "in" @155,252 14x22 Poppins 15px/600 #111111
- [ ] button @174,252 97x23 Poppins 15px/700 #A5391C gap 3px
- [ ] "Inglewood" @174,252 81x23 Poppins 15px/700 #A5391C transition opacity, transform 0.18s, 0.18s
- [ ] @28,285 290x163 bg #FFFFFF r 20px pad 14px gap 10px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] button @42,299 34x34 Poppins 16px/400 #111111
- [ ] image @42,299 34x34 r 50% fit cover
- [ ] "Lyssa" @86,306 41x20 Poppins 14px/700 #111111
- [ ] "Farmers market in Leimert then a picnic. Bring a blanket." @42,343 262x55 Poppins 15px/600 #111111
- [ ] button @42,407 116x26 Poppins 16px/400 #111111 gap 8px
- [ ] @42,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @44,409 22x22 r 50% fit cover
- [ ] @60,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @62,409 22x22 r 50% fit cover
- [ ] @78,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @80,409 22x22 r 50% fit cover
- [ ] "Erin" @112,411 25x18 Poppins 13px/700 #111111
- [ ] "+5" @141,411 17x18 Poppins 13px/400 #8A7F78
- [ ] button @207,411 19x19 Poppins 16px/400 #111111
- [ ] button "4" @240,410 31x20 Poppins 13px/400 #111111 gap 4px
- [ ] button @285,411 19x19 Poppins 16px/400 #111111
- [ ] @330,285 290x163 bg #FFFFFF r 20px pad 14px gap 10px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] button @344,299 34x34 Poppins 16px/400 #111111
- [ ] image @344,299 34x34 r 50% fit cover
- [ ] "Erin" @388,306 27x20 Poppins 14px/700 #111111
- [ ] "Thrifting on Melrose then brunch. Need 2 more." @344,343 262x55 Poppins 15px/600 #111111
- [ ] button @344,407 151x26 Poppins 16px/400 #111111 gap 8px
- [ ] @344,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @346,409 22x22 r 50% fit cover
- [ ] @362,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @364,409 22x22 r 50% fit cover
- [ ] @380,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @382,409 22x22 r 50% fit cover

### 4.2 Permission: notifications [P1]

- Note: Dev not observed.
- Note: Final spec checklist: not available for this frame.
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: Not capturednot captured

Changes (current dev -> target):

- [ ] NEEDS DESIGN. The final has per-chat and per-post notification toggles (the "Turn on notifications for this chat only" banner, plus a "On for this post only" toast) but no app-level notification pre-prompt.
- [ ] Recommendation: reuse the location pre-prompt sheet with a bell icon. Title "Know when your people pull up". Bullets: RSVP reminders, chat replies, Link time changes. "Turn on notifications" / "Not now". Show it after the first RSVP, not at launch.

### 4.3 Camera/mic permission explainer [P2]

- Note: Dev captured Dec 14, read-only.
- Dev build: `ba/dev_permexp.png`
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_permexp.png`

Changes (current dev -> target):

- [ ] Dev "Use your camera" explainer exists with the same three headings. Final layout: phone illustration with orange camera and yellow mic badges, title "Allow JoinLinks to access your camera and microphone" 18px/800 centered, each reason in a row with a tinted icon tile, Continue pinned to the bottom. Dev is left-aligned plain text with a photo icon and Continue in the middle of the screen.
- [ ] Final asks for camera AND microphone in one explainer. Dev asks for camera only.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] @12,12 390x844 bg #FFF6F0 pad 56px 24px 30px
- [ ] button @36,68 26x33 Poppins 16px/400 #111111
- [ ] @147,107 120x190 bg #1C1C1E r 24px shadow rgba(80, 40, 20, 0.25) 0px 10px 26px 0px
- [ ] @190,116 34x6 bg #3A3A3C r 3px
- [ ] @125,151 58x58 bg #A5391C r 29px shadow rgba(165, 57, 28, 0.35) 0px 6px 16px 0px
- [ ] @231,211 58x58 bg #F2A93B r 29px shadow rgba(120, 80, 0, 0.3) 0px 6px 16px 0px
- [ ] "Allow JoinLinks to access your camera and microphone" @36,315 342x53 Poppins 22px/800 #111111
- [ ] @36,391 40x40 bg #F6DED3 r 20px
- [ ] "How you will use this" @90,391 288x24 Poppins 15.5px/700 #111111
- [ ] "Take photos and videos for your posts and stories, and share" @90,417 288x39 Poppins 14px/400 #5A4F49
- [ ] @36,476 40x40 bg #F6DED3 r 20px
- [ ] "How we will use this" @90,476 288x24 Poppins 15.5px/700 #111111
- [ ] "Only while you are capturing something. We never record in t" @90,501 288x39 Poppins 14px/400 #5A4F49
- [ ] @36,561 40x40 bg #F6DED3 r 20px
- [ ] "How these settings work" @90,561 288x24 Poppins 15.5px/700 #111111
- [ ] "You can change access any time in your phone settings." @90,586 288x39 Poppins 14px/400 #5A4F49
- [ ] button "Continue" @36,772 342x54 Poppins 17px/600 #FFFFFF bg #A5391C r 25px pad 0px 22px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 4.4 Permission: camera / mic pre-prompt [P2]

- Dev build: `ba/dev_permexp.png`
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_permexp.png`

Changes (current dev -> target):

- [ ] Dev "Use your camera" explainer exists with the same three headings. Final layout: phone illustration with orange camera and yellow mic badges, title "Allow JoinLinks to access your camera and microphone" 18px/800 centered, each reason in a row with a tinted icon tile, Continue pinned to the bottom. Dev is left-aligned plain text with a photo icon and Continue in the middle of the screen.
- [ ] Final asks for camera AND microphone in one explainer. Dev asks for camera only.
- [ ] After Continue, dev fires the iOS prompt "JL Social Dev Would Like to Access the Camera". The app name in the prompt must read "JoinLinks".

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] @12,12 390x844 bg #FFF6F0 pad 56px 24px 30px
- [ ] button @36,68 26x33 Poppins 16px/400 #111111
- [ ] @147,107 120x190 bg #1C1C1E r 24px shadow rgba(80, 40, 20, 0.25) 0px 10px 26px 0px
- [ ] @190,116 34x6 bg #3A3A3C r 3px
- [ ] @125,151 58x58 bg #A5391C r 29px shadow rgba(165, 57, 28, 0.35) 0px 6px 16px 0px
- [ ] @231,211 58x58 bg #F2A93B r 29px shadow rgba(120, 80, 0, 0.3) 0px 6px 16px 0px
- [ ] "Allow JoinLinks to access your camera and microphone" @36,315 342x53 Poppins 22px/800 #111111
- [ ] @36,391 40x40 bg #F6DED3 r 20px
- [ ] "How you will use this" @90,391 288x24 Poppins 15.5px/700 #111111
- [ ] "Take photos and videos for your posts and stories, and share" @90,417 288x39 Poppins 14px/400 #5A4F49
- [ ] @36,476 40x40 bg #F6DED3 r 20px
- [ ] "How we will use this" @90,476 288x24 Poppins 15.5px/700 #111111
- [ ] "Only while you are capturing something. We never record in t" @90,501 288x39 Poppins 14px/400 #5A4F49
- [ ] @36,561 40x40 bg #F6DED3 r 20px
- [ ] "How these settings work" @90,561 288x24 Poppins 15.5px/700 #111111
- [ ] "You can change access any time in your phone settings." @90,586 288x39 Poppins 14px/400 #5A4F49
- [ ] button "Continue" @36,772 342x54 Poppins 17px/600 #FFFFFF bg #A5391C r 25px pad 0px 22px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 4.5 Permission: contacts [P2]

- Note: Final spec checklist: not available for this frame.
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: Not capturednot captured

Changes (current dev -> target):

- [ ] NEEDS DESIGN (partial). The final code has a contacts explainer path (invite from contacts) that I could not open headless.
- [ ] Recommendation: same pre-prompt sheet, users icon. "Find your friends on JoinLinks". "We only match numbers, we never text anyone without you." Trigger it from "Invite contacts", never at launch.

## Part 5: First-run and page tours

### 5.1 First-run Home tour: 6 steps (NEW Dec 14) [P1]

- Note: Dev tour steps were seen in earlier sessions; no fresh capture (it shows once per install).
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design (Dec 14 capture): `ba/cl14_home1.png`, `ba/cl14_home2.png`, `ba/cl14_home3.png`, `ba/cl14_home4.png`, `ba/cl14_home5.png`, `ba/cl14_home6.png`, `ba/cl14_dkhome1.png`

Changes (current dev -> target):

- [ ] Final order: 1 See who's down (the "What's going on in <area>" cards), 2 Change where you're at (the area chip, locopen), 3 Join a group chat to keep up, 4 Discover ("Find out what Links, communities and venues are happening near you.", bottom tab), 5 Make something (+), 6 Messages and notifications (header chat icon). The last button reads "Got it".
- [ ] Card in light mode: white #FFFFFF, 1px #EFE7E1 border, shadow 0 18px 40px rgba(40,20,10,.22). Title #1B1716, body #6B5F58. Next pill: #1B1716 with white text, 38px tall, radius 19, 700 14px. Back: a 38px round #F3EEE9 button with an arrow. Skip: #A79C94. Progress dashes: #E6DDD6, active #1B1716.
- [ ] Card in dark mode: dark glass, white text, white Next pill (see the final_dk_v_tour_* images).
- [ ] Spotlight: a 20px-radius hole with a 2px white ring and a rgba(12,8,6,.55) scrim, moving over .3s ease.
- [ ] Dev: the tour seen earlier was 4 steps ("1 OF 4") with different targets and copy. Rebuild it to this 6-step order and this card.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @26,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] image @189,70 36x36 r 0px fit fill
- [ ] button @346,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "11" @374,67 20x17 Poppins 10px/700 #FFFFFF bg #E0344B r 9px border 2px #FFFFFF pad 0px 4px
- [ ] "My" @28,134 20x20 Poppins 13px/700 #111111
- [ ] button "Links" @52,134 34x20 Poppins 13px/700 #111111
- [ ] button "Communities" @100,134 90x20 Poppins 13px/600 #A8A29E
- [ ] button @28,164 276x68 Poppins 16px/400 #111111 bg #FFFFFF r 20px pad 8px gap 12px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] image @36,172 52x52 r 12px fit cover
- [ ] "Chill by the Pool" @100,175 121x23 Poppins 15px/600 #111111
- [ ] "Sun 2:00 PM" @100,201 121x20 Poppins 13px/400 #6B6B73
- [ ] "Going" @233,183 60x30 Poppins 12px/600 #A5391C bg #F6DED3 r 14px pad 6px 12px
- [ ] button @314,164 302x68 Poppins 16px/400 #111111 bg #FFFFFF r 20px pad 8px gap 12px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] image @322,172 52x52 r 12px fit cover
- [ ] "Rooftop Day Party" @386,175 137x23 Poppins 15px/600 #111111
- [ ] "Sat Dec 5 · 2:00 PM" @386,201 137x20 Poppins 13px/400 #6B6B73
- [ ] "What's going on" @28,252 141x23 Poppins 15px/600 #111111
- [ ] "in" @155,252 14x22 Poppins 15px/600 #111111
- [ ] button @174,252 97x23 Poppins 15px/700 #A5391C gap 3px
- [ ] "Inglewood" @174,252 81x23 Poppins 15px/700 #A5391C transition opacity, transform 0.18s, 0.18s
- [ ] @28,285 290x163 bg #FFFFFF r 20px pad 14px gap 10px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] button @42,299 34x34 Poppins 16px/400 #111111
- [ ] image @42,299 34x34 r 50% fit cover
- [ ] "Kee" @86,306 27x20 Poppins 14px/700 #111111
- [ ] "Day party in DTLA Friday, tryna roll with a group." @42,343 262x55 Poppins 15px/600 #111111
- [ ] button @42,407 128x26 Poppins 16px/400 #111111 gap 8px
- [ ] @42,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @44,409 22x22 r 50% fit cover
- [ ] @60,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @62,409 22x22 r 50% fit cover
- [ ] @78,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @80,409 22x22 r 50% fit cover
- [ ] "Carla" @112,411 37x18 Poppins 13px/700 #111111
- [ ] "+9" @152,411 17x18 Poppins 13px/400 #8A7F78
- [ ] button @207,411 19x19 Poppins 16px/400 #111111
- [ ] button "8" @240,410 31x20 Poppins 13px/400 #111111 gap 4px
- [ ] button @285,411 19x19 Poppins 16px/400 #111111
- [ ] @330,285 290x163 bg #FFFFFF r 20px pad 14px gap 10px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] button @344,299 34x34 Poppins 16px/400 #111111
- [ ] image @344,299 34x34 r 50% fit cover
- [ ] "JenniferL" @388,306 66x20 Poppins 14px/700 #111111
- [ ] "Jazz at the World Stage Thursday. Splitting a table, who's i" @344,343 262x55 Poppins 15px/600 #111111
- [ ] button @344,407 128x26 Poppins 16px/400 #111111 gap 8px
- [ ] @344,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @346,409 22x22 r 50% fit cover
- [ ] @362,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @364,409 22x22 r 50% fit cover
- [ ] @380,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @382,409 22x22 r 50% fit cover

Polish later:

- [ ] Steps 2-6 images: final_v_tour_h2 ... h6. Dark: final_dk_v_tour_h1 ... h6.

### 5.2 Feed / Discover / Profile tours (NEW Dec 14) [P2]

- Dev build: `ba/dev_disc_links.png`
- Figma: Not capturednot in Figma
- Final design (Dec 14 capture): `ba/cl14_feed1.png`, `ba/cl14_feed2.png`, `ba/cl14_disc1.png`, `ba/cl14_disc2.png`, `ba/cl14_disc3.png`, `ba/cl14_disc4.png`, `ba/cl14_disc5.png`, `ba/cl14_prof1.png`, `ba/cl14_prof2.png`

Changes (current dev -> target):

- [ ] Feed tour: Post a story, then "Tap in ASAP" (here are some easy prompts to tap; the arrow tucks them away).
- [ ] Discover tour, 5 steps: Links tab ("Events happening near you: tonight, this weekend and midweek."), Communities tab ("Find a group near you and join their chat to keep up with every plan."), Venues tab ("Book a space for your next Link. Rooftops, lofts, gardens and more."), Search anything, See more. Each tab is highlighted on its own. There is NO save-bookmark tip and no tour on the Communities or Venues tabs themselves.
- [ ] Profile tour: Edit profile, Your communities. There is NO Settings tip. Dev showed "1 OF 3 Make it yours".
- [ ] Same card style as the Home tour.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @26,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Feed" @187,75 41x26 Poppins 17px/800 #111111 ls -0.2px
- [ ] button @346,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "11" @374,67 20x17 Poppins 10px/700 #FFFFFF bg #E0344B r 9px border 2px #FFFFFF pad 0px 4px
- [ ] button @12,126 74x89 Poppins 16px/400 #111111 gap 5px
- [ ] image @16,128 67x67 r 50% fit cover
- [ ] "+" @60,172 28x28 Poppins 18px/600 #FFFFFF bg #A5391C r 14px border 3px #F0ECE9
- [ ] "Your story" @19,201 60x14 Poppins 12px/400 #111111
- [ ] button @96,126 74x89 Poppins 16px/400 #111111 gap 5px
- [ ] image @101,129 65x65 r 50% fit cover
- [ ] "Caribbean Heritage Festival" @96,201 74x14 Poppins 12px/400 #111111
- [ ] button @180,126 74x89 Poppins 16px/400 #111111 gap 5px
- [ ] image @185,129 65x65 r 50% fit cover
- [ ] "Young, bLAck, & Outside" @180,201 74x14 Poppins 12px/400 #111111
- [ ] button @264,126 74x89 Poppins 16px/400 #111111 gap 5px
- [ ] image @269,129 65x65 r 50% fit cover
- [ ] "Chill by the Pool" @264,201 74x14 Poppins 12px/400 #111111
- [ ] button @348,126 74x89 Poppins 16px/400 #111111 gap 5px
- [ ] image @353,129 65x65 r 50% fit cover
- [ ] "Soundroom:002 House Music" @348,201 74x14 Poppins 12px/400 #111111
- [ ] @28,237 358x60 bg #FFFFFF r 24px 24px 0px 0px pad 8px 8px 8px 10px gap 10px
- [ ] image @38,247 40x40 r 50% fit cover
- [ ] textarea @88,245 244x44 Poppins 15px/400 #111111 bg #ECEDF1 r 22px pad 11px 16px
- [ ] button @342,249 36x36 Poppins 16px/400 #111111 bg #A5391C@0.08 r 18px
- [ ] @28,297 358x41 bg #FFFFFF r 0px 0px 24px 24px pad 0px 0px 10px gap 6px shadow rgba(0, 0, 0, 0.05) 0px 8px 14px 0px
- [ ] button "About you" @40,297 89x31 Poppins 12.5px/600 #5C524C bg #FAF7F5 r 14px border 1px #EFE7E1 pad 5px 11px
- [ ] button "Anybody down?" @135,297 126x31 Poppins 12.5px/600 #5C524C bg #FAF7F5 r 14px border 1px #EFE7E1 pad 5px 11px
- [ ] button "Start the convo" @268,297 121x31 Poppins 12.5px/600 #5C524C bg #FAF7F5 r 14px border 1px #EFE7E1 pad 5px 11px
- [ ] @28,350 358x195 bg #FFFFFF@0.78 r 22px border 1px #A5391C@0.05 pad 14px 16px gap 10px shadow rgba(255, 255, 255, 0.8) 0px 1px 0px 0px inset, rgba(80, 40, 20, 0.07) backdrop blur(16px) saturate(1.3)
- [ ] image @45,367 42x42 r 50% fit cover
- [ ] "WeLoveKaraoke" @97,365 131x24 Poppins 16px/600 #111111
- [ ] "The Blackout Game Night" @110,392 163x19 Poppins 12.5px/700 #A5391C
- [ ] "·" @277,393 3x18 Poppins 12px/400 #6B6B73
- [ ] "1d" @283,393 12x18 Poppins 12px/400 #6B6B73
- [ ] button @347,374 22x29 Poppins 16px/400 #111111
- [ ] "We sold out three Tuesdays in a row. Adding a second night, " @45,421 324x70 Poppins 16px/400 #111111
- [ ] button @47,509 104x20 Poppins 13.5px/400 #6B6B73 gap 6px
- [ ] image @47,509 20x20 r 10px fit cover
- [ ] image @59,509 20x20 r 10px fit cover
- [ ] image @71,509 20x20 r 10px fit cover
- [ ] "+22" @97,509 54x20 Poppins 13.5px/400 #6B6B73
- [ ] "Erin" @97,509 25x19 Poppins 13.5px/600 #111111
- [ ] button @246,508 21x21 Poppins 14px/400 #111111 gap 6px
- [ ] button @289,508 35x21 Poppins 14px/400 #111111 gap 6px
- [ ] "2" @316,508 8x21 Poppins 14px/400 #111111
- [ ] button @346,508 21x21 Poppins 14px/400 #111111 gap 6px
- [ ] @28,556 358x509 bg #FFFFFF@0.78 r 22px border 1px #A5391C@0.05 pad 14px 16px gap 10px shadow rgba(255, 255, 255, 0.8) 0px 1px 0px 0px inset, rgba(80, 40, 20, 0.07) backdrop blur(16px) saturate(1.3)
- [ ] image @45,573 42x42 r 50% fit cover
- [ ] "Terence" @97,571 66x24 Poppins 16px/600 #111111
- [ ] "40m" @97,598 27x18 Poppins 12px/400 #6B6B73
- [ ] "·" @128,598 3x18 Poppins 12px/400 #6B6B73
- [ ] "Inglewood" @135,598 62x18 Poppins 12px/400 #6B6B73
- [ ] button @347,579 22x29 Poppins 16px/400 #111111
- [ ] "Anyone down for a rooftop day party Saturday? Thinking we pu" @45,626 324x70 Poppins 16px/400 #111111
- [ ] button @45,705 324x252 Poppins 16px/400 #111111
- [ ] image @45,705 324x252 r 18px fit cover
- [ ] @28,760 358x70 bg #FFFFFF@0.6 r 35px border 1px #FFFFFF@0.75 pad 0px 10px shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] button @41,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] button @112,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] button @183,771 48x48 Poppins 16px/400 #111111
- [ ] @183,776 48x38 bg #A5391C r 19px shadow rgba(165, 57, 28, 0.4) 0px 4px 12px 0px
- [ ] button @234,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] button @305,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] image @324,779 30x30 r 15px fit cover
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s
- [ ] @20,289 374x57 r 20px shadow rgba(255, 255, 255, 0.9) 0px 0px 0px 2px, rgba(12, 8, 6, 0.55) 0px 0px transition all 0.3s
- [ ] @67,352 280x229 bg #FFFFFF r 22px border 1px #EFE7E1 pad 16px 16px 14px shadow rgba(40, 20, 10, 0.22) 0px 18px 40px 0px transition top, left 0.3s, 0.3s
- [ ] "Tap in ASAP" @84,385 246x28 Poppins 18px/700 #1B1716 ls -0.2px
- [ ] "Here are some easy prompts to tap you in. Tap one like About" @84,416 246x98 Poppins 13.5px/400 #6B5F58
- [ ] button "←" @210,528 38x38 Poppins 16px/400 #1B1716 bg #F3EEE9 r 50%
- [ ] button "Got it" @256,528 74x38 Poppins 14px/700 #FFFFFF bg #1B1716 r 19px pad 0px 18px

Polish later:

- [ ] Images: final_v_tour_feed*, final_v_tour_disc*, final_v_tour_prof*.

## Part 6: Navigation, icons and messaging

### 6.1 Icon set (dev vs final) [P1]

- Dev build: `ba/dev_menu.png`
- Figma: Not capturednot in Figma
- Final design: `ba/final_menu.png`

Changes (current dev -> target):

- [ ] Final uses ONE custom icon set: 47 icons on a 24x24 grid, stroke-width 2 (2.2 to 2.6 on small sizes), round caps and joins, no fills. Names: back, bank, bell, cal, cam, card, chat, check, check2, chev, clock, dots, edit, feed, flag, flip, gear, globe, heart, help, link, lock, mail, megaphone, menu, mic, music, pause, phone, photo, pin, plus, poll, qr, repeat, save, search, send, share, sliders, spark, ticket, tools, users, venue, wallet, x.
- [ ] Dev mixes SF Symbols and custom glyphs at different weights. Examples: envelope instead of chat, a thin 1.5px star for Memberships, a heart for Saved and liked (final uses save/bookmark), a check for Get verified (final uses check2 in a tile), and a grid for Hosting tools (final uses tools).
- [ ] Menu and settings rows: final puts each icon (20 to 22px, #A5391C) inside a 34px peach (#F6DED3) rounded tile. Dev shows bare icons.
- [ ] Tab bar: final is home, feed, orange + (56x40 pill #A5391C), search, and the user avatar (28px circle). Dev uses a generic person icon for profile.
- [ ] Chevrons: final is 18px, #B8B8BE, stroke 2.2. Dev chevrons are darker grey and thinner.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @26,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] image @189,70 36x36 r 0px fit fill
- [ ] button @346,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "11" @374,67 20x17 Poppins 10px/700 #FFFFFF bg #E0344B r 9px border 2px #FFFFFF pad 0px 4px
- [ ] "My" @28,134 20x20 Poppins 13px/700 #111111
- [ ] button "Links" @52,134 34x20 Poppins 13px/700 #111111
- [ ] button "Communities" @100,134 90x20 Poppins 13px/600 #A8A29E
- [ ] button @28,164 276x68 Poppins 16px/400 #111111 bg #FFFFFF r 20px pad 8px gap 12px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] image @36,172 52x52 r 12px fit cover
- [ ] "Chill by the Pool" @100,175 121x23 Poppins 15px/600 #111111
- [ ] "Sun 2:00 PM" @100,201 121x20 Poppins 13px/400 #6B6B73
- [ ] "Going" @233,183 60x30 Poppins 12px/600 #A5391C bg #F6DED3 r 14px pad 6px 12px
- [ ] button @314,164 302x68 Poppins 16px/400 #111111 bg #FFFFFF r 20px pad 8px gap 12px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] image @322,172 52x52 r 12px fit cover
- [ ] "Rooftop Day Party" @386,175 137x23 Poppins 15px/600 #111111
- [ ] "Sat Dec 5 · 2:00 PM" @386,201 137x20 Poppins 13px/400 #6B6B73
- [ ] "What's going on" @28,252 141x23 Poppins 15px/600 #111111
- [ ] "in" @155,252 14x22 Poppins 15px/600 #111111
- [ ] button @174,252 97x23 Poppins 15px/700 #A5391C gap 3px
- [ ] "Inglewood" @174,252 81x23 Poppins 15px/700 #A5391C transition opacity, transform 0.18s, 0.18s
- [ ] @28,285 290x163 bg #FFFFFF r 20px pad 14px gap 10px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] button @42,299 34x34 Poppins 16px/400 #111111
- [ ] image @42,299 34x34 r 50% fit cover
- [ ] "Kee" @86,306 27x20 Poppins 14px/700 #111111
- [ ] "Day party in DTLA Friday, tryna roll with a group." @42,343 262x55 Poppins 15px/600 #111111
- [ ] button @42,407 128x26 Poppins 16px/400 #111111 gap 8px
- [ ] @42,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @44,409 22x22 r 50% fit cover
- [ ] @60,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @62,409 22x22 r 50% fit cover
- [ ] @78,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @80,409 22x22 r 50% fit cover
- [ ] "Carla" @112,411 37x18 Poppins 13px/700 #111111
- [ ] "+9" @152,411 17x18 Poppins 13px/400 #8A7F78
- [ ] button @207,411 19x19 Poppins 16px/400 #111111
- [ ] button "8" @240,410 31x20 Poppins 13px/400 #111111 gap 4px
- [ ] button @285,411 19x19 Poppins 16px/400 #111111
- [ ] @330,285 290x163 bg #FFFFFF r 20px pad 14px gap 10px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] button @344,299 34x34 Poppins 16px/400 #111111
- [ ] image @344,299 34x34 r 50% fit cover
- [ ] "JenniferL" @388,306 66x20 Poppins 14px/700 #111111
- [ ] "Jazz at the World Stage Thursday. Splitting a table, who's i" @344,343 262x55 Poppins 15px/600 #111111
- [ ] button @344,407 128x26 Poppins 16px/400 #111111 gap 8px
- [ ] @344,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @346,409 22x22 r 50% fit cover
- [ ] @362,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @364,409 22x22 r 50% fit cover
- [ ] @380,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @382,409 22x22 r 50% fit cover

### 6.2 Messaging icon and badge (everywhere) [P1]

- Dev build: `ba/dev_home.png`
- Figma: `ba/figma_home.png`
- Final design: `ba/final_home.png`

Changes (current dev -> target):

- [ ] Dev uses an ENVELOPE outline icon (about 30px, 2px stroke, black) top-right on Home, Feed and Discover, with NO unread badge. Final uses a CHAT BUBBLE (ic chat, 24px, stroke 2, #111) with a red count badge.
- [ ] Badge spec: #E0344B fill, white 10px/700, radius 9px, 2px white border, padding 0 4px, top-right of the icon at (+28,+1). Shows the total unread (11 on Home/Feed, 12 when the RSVP thread arrives).
- [ ] Inside Inbox: the tab badges are 10.5px/700 on #E0344B, radius 9px, inline and centered next to "Messages" and "Activity". Dev Inbox tabs have no badges.
- [ ] The hamburger also gets a 7px red dot when Help & how-to is unseen.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @26,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] image @189,70 36x36 r 0px fit fill
- [ ] button @346,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "11" @374,67 20x17 Poppins 10px/700 #FFFFFF bg #E0344B r 9px border 2px #FFFFFF pad 0px 4px
- [ ] "My" @28,134 20x20 Poppins 13px/700 #111111
- [ ] button "Links" @52,134 34x20 Poppins 13px/700 #111111
- [ ] button "Communities" @100,134 90x20 Poppins 13px/600 #A8A29E
- [ ] button @28,164 276x68 Poppins 16px/400 #111111 bg #FFFFFF r 20px pad 8px gap 12px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] image @36,172 52x52 r 12px fit cover
- [ ] "Chill by the Pool" @100,175 121x23 Poppins 15px/600 #111111
- [ ] "Sun 2:00 PM" @100,201 121x20 Poppins 13px/400 #6B6B73
- [ ] "Going" @233,183 60x30 Poppins 12px/600 #A5391C bg #F6DED3 r 14px pad 6px 12px
- [ ] button @314,164 302x68 Poppins 16px/400 #111111 bg #FFFFFF r 20px pad 8px gap 12px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] image @322,172 52x52 r 12px fit cover
- [ ] "Rooftop Day Party" @386,175 137x23 Poppins 15px/600 #111111
- [ ] "Sat Dec 5 · 2:00 PM" @386,201 137x20 Poppins 13px/400 #6B6B73
- [ ] "What's going on" @28,252 141x23 Poppins 15px/600 #111111
- [ ] "in" @155,252 14x22 Poppins 15px/600 #111111
- [ ] button @174,252 97x23 Poppins 15px/700 #A5391C gap 3px
- [ ] "Inglewood" @174,252 81x23 Poppins 15px/700 #A5391C transition opacity, transform 0.18s, 0.18s
- [ ] @28,285 290x163 bg #FFFFFF r 20px pad 14px gap 10px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] button @42,299 34x34 Poppins 16px/400 #111111
- [ ] image @42,299 34x34 r 50% fit cover
- [ ] "JenniferL" @86,306 66x20 Poppins 14px/700 #111111
- [ ] "Jazz at the World Stage Thursday. Splitting a table, who's i" @42,343 262x55 Poppins 15px/600 #111111
- [ ] button @42,407 128x26 Poppins 16px/400 #111111 gap 8px
- [ ] @42,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @44,409 22x22 r 50% fit cover
- [ ] @60,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @62,409 22x22 r 50% fit cover
- [ ] @78,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @80,409 22x22 r 50% fit cover
- [ ] "Carla" @112,411 37x18 Poppins 13px/700 #111111
- [ ] "+4" @152,411 17x18 Poppins 13px/400 #8A7F78
- [ ] button @207,411 19x19 Poppins 16px/400 #111111
- [ ] button "3" @240,410 31x20 Poppins 13px/400 #111111 gap 4px
- [ ] button @285,411 19x19 Poppins 16px/400 #111111
- [ ] @330,285 290x163 bg #FFFFFF r 20px pad 14px gap 10px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] button @344,299 34x34 Poppins 16px/400 #111111
- [ ] image @344,299 34x34 r 50% fit cover
- [ ] "Dee" @388,306 27x20 Poppins 14px/700 #111111
- [ ] "Who's down for tacos in Leimert after work? 🌮" @344,343 262x55 Poppins 15px/600 #111111
- [ ] button @344,407 152x26 Poppins 16px/400 #111111 gap 8px
- [ ] @344,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @346,409 22x22 r 50% fit cover
- [ ] @362,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @364,409 22x22 r 50% fit cover
- [ ] @380,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @382,409 22x22 r 50% fit cover

### 6.3 Get a badge + phone-share consent (NEW Dec 14) [P1]

- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design (Dec 14 capture): `ba/cl14_badge.png`, `ba/cl14_badge_consent.png`

Changes (current dev -> target):

- [ ] Final: the "Get a badge" card (in the menu and the Edit profile row) opens a sheet "Get a badge" ("Badges let people know you're tapped in. Apply for one or both."). It has a Plug card (blue check) and a Creator card (orange star), each with an orange Apply pill.
- [ ] Apply opens a consent sheet: share your phone number with the JL Team so they can text you about the application. "Share my number and apply" / "Not now". The application is only sent after agreeing.
- [ ] Dev: no badge apply flow at all.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @26,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] image @189,70 36x36 r 0px fit fill
- [ ] button @346,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "12" @373,67 21x17 Poppins 10px/700 #FFFFFF bg #E0344B r 9px border 2px #FFFFFF pad 0px 4px
- [ ] "My" @28,134 20x20 Poppins 13px/700 #111111
- [ ] button "Links" @52,134 34x20 Poppins 13px/700 #111111
- [ ] button "Communities" @100,134 90x20 Poppins 13px/600 #A8A29E
- [ ] button @28,164 276x68 Poppins 16px/400 #111111 bg #FFFFFF r 20px pad 8px gap 12px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] image @36,172 52x52 r 12px fit cover
- [ ] "Chill by the Pool" @100,175 121x23 Poppins 15px/600 #111111
- [ ] "Sun 2:00 PM" @100,201 121x20 Poppins 13px/400 #6B6B73
- [ ] "Going" @233,183 60x30 Poppins 12px/600 #A5391C bg #F6DED3 r 14px pad 6px 12px
- [ ] button @314,164 302x68 Poppins 16px/400 #111111 bg #FFFFFF r 20px pad 8px gap 12px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] image @322,172 52x52 r 12px fit cover
- [ ] "Rooftop Day Party" @386,175 137x23 Poppins 15px/600 #111111
- [ ] "Sat Dec 5 · 2:00 PM" @386,201 137x20 Poppins 13px/400 #6B6B73
- [ ] "What's going on" @28,252 141x23 Poppins 15px/600 #111111
- [ ] "in" @155,252 14x22 Poppins 15px/600 #111111
- [ ] button @174,252 97x23 Poppins 15px/700 #A5391C gap 3px
- [ ] "Inglewood" @174,252 81x23 Poppins 15px/700 #A5391C transition opacity, transform 0.18s, 0.18s
- [ ] @28,285 290x163 bg #FFFFFF r 20px pad 14px gap 10px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] button @42,299 34x34 Poppins 16px/400 #111111
- [ ] image @42,299 34x34 r 50% fit cover
- [ ] "Kee" @86,306 27x20 Poppins 14px/700 #111111
- [ ] "Day party in DTLA Friday, tryna roll with a group." @42,343 262x55 Poppins 15px/600 #111111
- [ ] button @42,407 128x26 Poppins 16px/400 #111111 gap 8px
- [ ] @42,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @44,409 22x22 r 50% fit cover
- [ ] @60,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @62,409 22x22 r 50% fit cover
- [ ] @78,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @80,409 22x22 r 50% fit cover
- [ ] "Carla" @112,411 37x18 Poppins 13px/700 #111111
- [ ] "+9" @152,411 17x18 Poppins 13px/400 #8A7F78
- [ ] button @207,411 19x19 Poppins 16px/400 #111111
- [ ] button "8" @240,410 31x20 Poppins 13px/400 #111111 gap 4px
- [ ] button @285,411 19x19 Poppins 16px/400 #111111
- [ ] @330,285 290x163 bg #FFFFFF r 20px pad 14px gap 10px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] button @344,299 34x34 Poppins 16px/400 #111111
- [ ] image @344,299 34x34 r 50% fit cover
- [ ] "JenniferL" @388,306 66x20 Poppins 14px/700 #111111
- [ ] "Jazz at the World Stage Thursday. Splitting a table, who's i" @344,343 262x55 Poppins 15px/600 #111111
- [ ] button @344,407 128x26 Poppins 16px/400 #111111 gap 8px
- [ ] @344,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @346,409 22x22 r 50% fit cover
- [ ] @362,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @364,409 22x22 r 50% fit cover
- [ ] @380,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @382,409 22x22 r 50% fit cover

### 6.4 Help & Tutorials sheet (NEW Dec 14) [P1]

- Dev build: `ba/dev_menu.png`
- Figma: Not capturednot in Figma
- Final design (Dec 14 capture): `ba/cl14_help.png`

Changes (current dev -> target):

- [ ] Final: a menu row "Help & Tutorials" opens a sheet with a back arrow to the menu, title "Help & Tutorials", sub "Tap one and we take you there."
- [ ] Five rows, each replaying a tutorial (JLtour h_<key>): Tour of Home / How the Feed works / How Discover works / How do I post a story? / How do I book a venue? / Where are my tickets?
- [ ] No "Updates vs Chat" and no "Who sees my post". Bottom line: "Still need help? Message the JL Team" (the link in orange).
- [ ] Dev: none of this exists. Dev only has a "Need help" row that opens support chat.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @26,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] image @189,70 36x36 r 0px fit fill
- [ ] button @346,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "11" @374,67 20x17 Poppins 10px/700 #FFFFFF bg #E0344B r 9px border 2px #FFFFFF pad 0px 4px
- [ ] "My" @28,134 20x20 Poppins 13px/700 #111111
- [ ] button "Links" @52,134 34x20 Poppins 13px/700 #111111
- [ ] button "Communities" @100,134 90x20 Poppins 13px/600 #A8A29E
- [ ] button @28,164 276x68 Poppins 16px/400 #111111 bg #FFFFFF r 20px pad 8px gap 12px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] image @36,172 52x52 r 12px fit cover
- [ ] "Chill by the Pool" @100,175 121x23 Poppins 15px/600 #111111
- [ ] "Sun 2:00 PM" @100,201 121x20 Poppins 13px/400 #6B6B73
- [ ] "Going" @233,183 60x30 Poppins 12px/600 #A5391C bg #F6DED3 r 14px pad 6px 12px
- [ ] button @314,164 302x68 Poppins 16px/400 #111111 bg #FFFFFF r 20px pad 8px gap 12px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] image @322,172 52x52 r 12px fit cover
- [ ] "Rooftop Day Party" @386,175 137x23 Poppins 15px/600 #111111
- [ ] "Sat Dec 5 · 2:00 PM" @386,201 137x20 Poppins 13px/400 #6B6B73
- [ ] "What's going on" @28,252 141x23 Poppins 15px/600 #111111
- [ ] "in" @155,252 14x22 Poppins 15px/600 #111111
- [ ] button @174,252 97x23 Poppins 15px/700 #A5391C gap 3px
- [ ] "Inglewood" @174,252 81x23 Poppins 15px/700 #A5391C transition opacity, transform 0.18s, 0.18s
- [ ] @28,285 290x163 bg #FFFFFF r 20px pad 14px gap 10px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] button @42,299 34x34 Poppins 16px/400 #111111
- [ ] image @42,299 34x34 r 50% fit cover
- [ ] "Kee" @86,306 27x20 Poppins 14px/700 #111111
- [ ] "Day party in DTLA Friday, tryna roll with a group." @42,343 262x55 Poppins 15px/600 #111111
- [ ] button @42,407 128x26 Poppins 16px/400 #111111 gap 8px
- [ ] @42,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @44,409 22x22 r 50% fit cover
- [ ] @60,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @62,409 22x22 r 50% fit cover
- [ ] @78,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @80,409 22x22 r 50% fit cover
- [ ] "Carla" @112,411 37x18 Poppins 13px/700 #111111
- [ ] "+9" @152,411 17x18 Poppins 13px/400 #8A7F78
- [ ] button @207,411 19x19 Poppins 16px/400 #111111
- [ ] button "8" @240,410 31x20 Poppins 13px/400 #111111 gap 4px
- [ ] button @285,411 19x19 Poppins 16px/400 #111111
- [ ] @330,285 290x163 bg #FFFFFF r 20px pad 14px gap 10px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] button @344,299 34x34 Poppins 16px/400 #111111
- [ ] image @344,299 34x34 r 50% fit cover
- [ ] "JenniferL" @388,306 66x20 Poppins 14px/700 #111111
- [ ] "Jazz at the World Stage Thursday. Splitting a table, who's i" @344,343 262x55 Poppins 15px/600 #111111
- [ ] button @344,407 128x26 Poppins 16px/400 #111111 gap 8px
- [ ] @344,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @346,409 22x22 r 50% fit cover
- [ ] @362,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @364,409 22x22 r 50% fit cover
- [ ] @380,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @382,409 22x22 r 50% fit cover

### 6.5 Menu (hamburger) [P1]

- Dev build: `ba/dev_menu.png`
- Figma: `ba/figma_menu.png`
- Final design (Dec 14 capture): `ba/cl14_menu.png`, `ba/cl14_dk_menu.png`

Changes (current dev -> target):

- [ ] UPDATED Dec 14. Final rows: My Tickets, Hosting tools, Help & Tutorials, Settings, Book a venue (last row). Then a full-width "Get a badge" grey card with a light orange border, then the Theme switch (Light / Dark / Auto, selected = white pill). No dot on Help.
- [ ] Dev: Switch Profile, Need help, Tickets, Rewards, Hosting tools, Settings, Theme segmented, Log out.
- [ ] Remove "Switch Profile", "Rewards" and "Log out" (Log out lives in Settings).
- [ ] Add "Help & Tutorials" (opens the help sheet), "Book a venue" (opens Discover > Venues) and the "Get a badge" card (opens the badge sheet).
- [ ] Profile row shows the avatar photo + name + @handle with a chevron.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @26,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] image @189,70 36x36 r 0px fit fill
- [ ] button @346,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "11" @374,67 20x17 Poppins 10px/700 #FFFFFF bg #E0344B r 9px border 2px #FFFFFF pad 0px 4px
- [ ] "My" @28,134 20x20 Poppins 13px/700 #111111
- [ ] button "Links" @52,134 34x20 Poppins 13px/700 #111111
- [ ] button "Communities" @100,134 90x20 Poppins 13px/600 #A8A29E
- [ ] button @28,164 276x68 Poppins 16px/400 #111111 bg #FFFFFF r 20px pad 8px gap 12px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] image @36,172 52x52 r 12px fit cover
- [ ] "Chill by the Pool" @100,175 121x23 Poppins 15px/600 #111111
- [ ] "Sun 2:00 PM" @100,201 121x20 Poppins 13px/400 #6B6B73
- [ ] "Going" @233,183 60x30 Poppins 12px/600 #A5391C bg #F6DED3 r 14px pad 6px 12px
- [ ] button @314,164 302x68 Poppins 16px/400 #111111 bg #FFFFFF r 20px pad 8px gap 12px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] image @322,172 52x52 r 12px fit cover
- [ ] "Rooftop Day Party" @386,175 137x23 Poppins 15px/600 #111111
- [ ] "Sat Dec 5 · 2:00 PM" @386,201 137x20 Poppins 13px/400 #6B6B73
- [ ] "What's going on" @28,252 141x23 Poppins 15px/600 #111111
- [ ] "in" @155,252 14x22 Poppins 15px/600 #111111
- [ ] button @174,252 97x23 Poppins 15px/700 #A5391C gap 3px
- [ ] "Inglewood" @174,252 81x23 Poppins 15px/700 #A5391C transition opacity, transform 0.18s, 0.18s
- [ ] @28,285 290x163 bg #FFFFFF r 20px pad 14px gap 10px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] button @42,299 34x34 Poppins 16px/400 #111111
- [ ] image @42,299 34x34 r 50% fit cover
- [ ] "Kee" @86,306 27x20 Poppins 14px/700 #111111
- [ ] "Day party in DTLA Friday, tryna roll with a group." @42,343 262x55 Poppins 15px/600 #111111
- [ ] button @42,407 128x26 Poppins 16px/400 #111111 gap 8px
- [ ] @42,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @44,409 22x22 r 50% fit cover
- [ ] @60,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @62,409 22x22 r 50% fit cover
- [ ] @78,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @80,409 22x22 r 50% fit cover
- [ ] "Carla" @112,411 37x18 Poppins 13px/700 #111111
- [ ] "+9" @152,411 17x18 Poppins 13px/400 #8A7F78
- [ ] button @207,411 19x19 Poppins 16px/400 #111111
- [ ] button "8" @240,410 31x20 Poppins 13px/400 #111111 gap 4px
- [ ] button @285,411 19x19 Poppins 16px/400 #111111
- [ ] @330,285 290x163 bg #FFFFFF r 20px pad 14px gap 10px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] button @344,299 34x34 Poppins 16px/400 #111111
- [ ] image @344,299 34x34 r 50% fit cover
- [ ] "JenniferL" @388,306 66x20 Poppins 14px/700 #111111
- [ ] "Jazz at the World Stage Thursday. Splitting a table, who's i" @344,343 262x55 Poppins 15px/600 #111111
- [ ] button @344,407 128x26 Poppins 16px/400 #111111 gap 8px
- [ ] @344,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @346,409 22x22 r 50% fit cover
- [ ] @362,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @364,409 22x22 r 50% fit cover
- [ ] @380,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @382,409 22x22 r 50% fit cover

Polish later:

- [ ] Sheet: radius 28px top corners, padding 12px 20px 34px. Grab handle 40x5px #D5D5DA.
- [ ] Scrim with a blurred backdrop. Dev uses a flat dark dim with no blur.
- [ ] Open animation: translateY(100%) to 0 over .24s ease-out.
- [ ] Rows sit in one rounded group card with icon tiles. Dev uses separator lines on white.

### 6.6 Area picker sheet [P1]

- Dev build: `ba/dev_area.png`
- Figma: `ba/figma_area.png`
- Final design: `ba/final_area.png`

Changes (current dev -> target):

- [ ] Final is "Find your people", with the sub "Community and location go hand in hand. Pick your area or school." Dev is "Choose an area".
- [ ] Final has one search ("Type an area or college"), quick chips (Hyde Park, LMU with a cap emoji, View Park), and a live map with the current pin and an "Inglewood - See what's going on around here" card. Dev has a list: Near me, Southern California, Current, Popular areas, Everywhere, Los Angeles County (142 cities), All areas.
- [ ] Area granularity: final is neighborhood/college level (Inglewood). Dev defaults to city level (Los Angeles). Defaults need to be neighborhood.
- [ ] Remove "Everywhere" and county drill-down from the main sheet.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @26,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] image @189,70 36x36 r 0px fit fill
- [ ] button @346,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "1" @377,67 17x17 Poppins 10px/700 #FFFFFF bg #E0344B r 9px border 2px #FFFFFF pad 0px 4px
- [ ] "My" @28,134 20x20 Poppins 13px/700 #111111
- [ ] button "Links" @52,134 34x20 Poppins 13px/700 #111111
- [ ] button "Communities" @100,134 90x20 Poppins 13px/600 #A8A29E
- [ ] button @28,164 276x68 Poppins 16px/400 #111111 bg #FFFFFF r 20px pad 8px gap 12px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] image @36,172 52x52 r 12px fit cover
- [ ] "Chill by the Pool" @100,175 121x23 Poppins 15px/600 #111111
- [ ] "Sun 2:00 PM" @100,201 121x20 Poppins 13px/400 #6B6B73
- [ ] "Going" @233,183 60x30 Poppins 12px/600 #A5391C bg #F6DED3 r 14px pad 6px 12px
- [ ] button @314,164 302x68 Poppins 16px/400 #111111 bg #FFFFFF r 20px pad 8px gap 12px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] image @322,172 52x52 r 12px fit cover
- [ ] "Rooftop Day Party" @386,175 137x23 Poppins 15px/600 #111111
- [ ] "Sat Dec 5 · 2:00 PM" @386,201 137x20 Poppins 13px/400 #6B6B73
- [ ] "What's going on" @28,252 141x23 Poppins 15px/600 #111111
- [ ] "in" @155,252 14x22 Poppins 15px/600 #111111
- [ ] button @174,252 97x23 Poppins 15px/700 #A5391C gap 3px
- [ ] "Inglewood" @174,252 81x23 Poppins 15px/700 #A5391C transition opacity, transform 0.18s, 0.18s
- [ ] @28,285 290x163 bg #FFFFFF r 20px pad 14px gap 10px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] button @42,299 34x34 Poppins 16px/400 #111111
- [ ] image @42,299 34x34 r 50% fit cover
- [ ] "JenniferL" @86,306 66x20 Poppins 14px/700 #111111
- [ ] "Jazz at the World Stage Thursday. Splitting a table, who's i" @42,343 262x55 Poppins 15px/600 #111111
- [ ] button @42,407 128x26 Poppins 16px/400 #111111 gap 8px
- [ ] @42,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @44,409 22x22 r 50% fit cover
- [ ] @60,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @62,409 22x22 r 50% fit cover
- [ ] @78,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @80,409 22x22 r 50% fit cover
- [ ] "Carla" @112,411 37x18 Poppins 13px/700 #111111
- [ ] "+4" @152,411 17x18 Poppins 13px/400 #8A7F78
- [ ] button @207,411 19x19 Poppins 16px/400 #111111
- [ ] button "3" @240,410 31x20 Poppins 13px/400 #111111 gap 4px
- [ ] button @285,411 19x19 Poppins 16px/400 #111111
- [ ] @330,285 290x163 bg #FFFFFF r 20px pad 14px gap 10px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] button @344,299 34x34 Poppins 16px/400 #111111
- [ ] image @344,299 34x34 r 50% fit cover
- [ ] "Dee" @388,306 27x20 Poppins 14px/700 #111111
- [ ] "Who's down for tacos in Leimert after work? 🌮" @344,343 262x55 Poppins 15px/600 #111111
- [ ] button @344,407 152x26 Poppins 16px/400 #111111 gap 8px
- [ ] @344,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @346,409 22x22 r 50% fit cover
- [ ] @362,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @364,409 22x22 r 50% fit cover
- [ ] @380,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @382,409 22x22 r 50% fit cover

Polish later:

- [ ] Title 18px/700, sub 13px grey. The search field is white with a 1px light border, radius about 16px.
- [ ] Chips: white, radius 14px, 13px/600.

### 6.7 Location (Settings) [P1]

- Dev build: `ba/dev_locset.png`
- Figma: `ba/figma_area.png`
- Final design: `ba/final_v_locset.png`

Changes (current dev -> target):

- [ ] Final is a full screen: "Location", sub "Community and location go hand in hand. Pick your area or school.", search "Type an area or college", chips (Hyde Park, LMU, View Park), and a map with an "Inglewood - See what's going on around here" card. Dev is a "Home area" sheet: Search places, Use my location, Your home (Southern California, 5 counties), Popular areas, All areas, and a "Set Southern California as home" button.
- [ ] Home area must be a neighborhood or college, not a region. Remove county/region choices.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Location" @168,74 78x28 Poppins 18px/600 #111111
- [ ] "Community and location go hand in hand. Pick your area or sc" @32,114 350x41 Poppins 14px/400 #6B6B73
- [ ] @32,173 350x58 bg #FFFFFF@0.8 r 20px border 1px #502814@0.1 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] input @81,189 284x25 Poppins 15px/400 #111111 pad 1px 2px
- [ ] button "Hyde Park" @12,269 126x40 Poppins 14px/600 #1B1716 bg #FFFFFF@0.7 r 20px border 1px #502814@0.1 pad 0px 26px gap 6px transition transform 0.15s
- [ ] button "🎓 LMU" @146,269 100x40 Poppins 14px/600 #1B1716 bg #FFFFFF@0.7 r 20px border 1px #502814@0.1 pad 0px 26px gap 6px transition transform 0.15s
- [ ] button "View Park" @254,269 123x40 Poppins 14px/600 #1B1716 bg #FFFFFF@0.7 r 20px border 1px #502814@0.1 pad 0px 26px gap 6px transition transform 0.15s
- [ ] button "Ladera Heights" @385,269 161x40 Poppins 14px/600 #1B1716 bg #FFFFFF@0.7 r 20px border 1px #502814@0.1 pad 0px 26px gap 6px transition transform 0.15s
- [ ] @12,329 390x400 bg #F1E9E1 r 20px border 1px #502814@0.08
- [ ] button @25,662 364x53 Poppins 16px/400 #111111 bg #FFFCF9@0.92 r 16px pad 10px 14px gap 10px shadow rgba(80, 40, 20, 0.15) 0px 4px 16px 0px backdrop blur(12px)
- [ ] "Inglewood" @69,672 306x18 Poppins 14.5px/700 #111111
- [ ] "See what's going on around here" @69,691 306x15 Poppins 12px/400 #6B6B73
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

Polish later:

- [ ] Use the same component as the Home area picker (one component, two entry points).

## Part 7: Home

### 7.1 Home [P1]

- Note: Dec 14 dev build, logged in as @terence (test data).
- Dev build: `ba/dev_home.png`
- Figma: `ba/figma_home.png`
- Final design: `ba/final_home.png`

Changes (current dev -> target):

- [ ] Section order differs. Final: My Links / Communities switch, then your Links row (Chill by the Pool, Going pill), then "What's going on in Inglewood" posts, then "Group chats you need to join" with photo cards and Active now badge. Dev: Communities row, then "Join the plans", then "Popular this week" flyer cards.
- [ ] Rename "Join the plans" to "What's going on in <area>", with the area name itself as the orange tappable picker (15px/700 #A5391C) inline in the title. Dev puts "Los Angeles v" as a separate right-aligned control.
- [ ] Remove "Popular this week" from Home. Final replaces it with "Group chats you need to join" (cover photo, "Active now" green-dot pill, title, 2-line blurb, member faces + "+48 more").
- [ ] Post cards on Home need the friend-faces row ("Carla +9") plus like / comment count / share. Dev cards show only the icons, with no faces and no counts.
- [ ] Dev has an inline "Who's down for... / Post" composer card as the second card in the row. Final has no composer on Home; posting lives on Feed.
- [ ] Inbox icon: final uses a chat bubble with a red count badge (#E0344B, 10px/700 white, radius 9px). Dev uses an envelope with no badge.
- [ ] Hamburger shows a red unseen dot in final (Help & how-to is new). Dev has no dot.
- [ ] Profile tab: final shows the user's avatar photo in the tab bar. Dev shows a generic person icon.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @26,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] image @189,70 36x36 r 0px fit fill
- [ ] button @346,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "11" @374,67 20x17 Poppins 10px/700 #FFFFFF bg #E0344B r 9px border 2px #FFFFFF pad 0px 4px
- [ ] "My" @28,134 20x20 Poppins 13px/700 #111111
- [ ] button "Links" @52,134 34x20 Poppins 13px/700 #111111
- [ ] button "Communities" @100,134 90x20 Poppins 13px/600 #A8A29E
- [ ] button @28,164 276x68 Poppins 16px/400 #111111 bg #FFFFFF r 20px pad 8px gap 12px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] image @36,172 52x52 r 12px fit cover
- [ ] "Chill by the Pool" @100,175 121x23 Poppins 15px/600 #111111
- [ ] "Sun 2:00 PM" @100,201 121x20 Poppins 13px/400 #6B6B73
- [ ] "Going" @233,183 60x30 Poppins 12px/600 #A5391C bg #F6DED3 r 14px pad 6px 12px
- [ ] button @314,164 302x68 Poppins 16px/400 #111111 bg #FFFFFF r 20px pad 8px gap 12px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] image @322,172 52x52 r 12px fit cover
- [ ] "Rooftop Day Party" @386,175 137x23 Poppins 15px/600 #111111
- [ ] "Sat Dec 5 · 2:00 PM" @386,201 137x20 Poppins 13px/400 #6B6B73
- [ ] "What's going on" @28,252 141x23 Poppins 15px/600 #111111
- [ ] "in" @155,252 14x22 Poppins 15px/600 #111111
- [ ] button @174,252 97x23 Poppins 15px/700 #A5391C gap 3px
- [ ] "Inglewood" @174,252 81x23 Poppins 15px/700 #A5391C transition opacity, transform 0.18s, 0.18s
- [ ] @28,285 290x163 bg #FFFFFF r 20px pad 14px gap 10px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] button @42,299 34x34 Poppins 16px/400 #111111
- [ ] image @42,299 34x34 r 50% fit cover
- [ ] "JenniferL" @86,306 66x20 Poppins 14px/700 #111111
- [ ] "Jazz at the World Stage Thursday. Splitting a table, who's i" @42,343 262x55 Poppins 15px/600 #111111
- [ ] button @42,407 128x26 Poppins 16px/400 #111111 gap 8px
- [ ] @42,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @44,409 22x22 r 50% fit cover
- [ ] @60,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @62,409 22x22 r 50% fit cover
- [ ] @78,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @80,409 22x22 r 50% fit cover
- [ ] "Carla" @112,411 37x18 Poppins 13px/700 #111111
- [ ] "+4" @152,411 17x18 Poppins 13px/400 #8A7F78
- [ ] button @207,411 19x19 Poppins 16px/400 #111111
- [ ] button "3" @240,410 31x20 Poppins 13px/400 #111111 gap 4px
- [ ] button @285,411 19x19 Poppins 16px/400 #111111
- [ ] @330,285 290x163 bg #FFFFFF r 20px pad 14px gap 10px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] button @344,299 34x34 Poppins 16px/400 #111111
- [ ] image @344,299 34x34 r 50% fit cover
- [ ] "Dee" @388,306 27x20 Poppins 14px/700 #111111
- [ ] "Who's down for tacos in Leimert after work? 🌮" @344,343 262x55 Poppins 15px/600 #111111
- [ ] button @344,407 152x26 Poppins 16px/400 #111111 gap 8px
- [ ] @344,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @346,409 22x22 r 50% fit cover
- [ ] @362,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @364,409 22x22 r 50% fit cover
- [ ] @380,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @382,409 22x22 r 50% fit cover

Polish later:

- [ ] Segment labels "My Links" 13px/700 #111 and inactive "Communities" 13px/600 #A8A29E. Dev is about 17px with the active tab on the right.
- [ ] Link row titles 15px/600 #111, meta 13px/400 #6B6B73. Status pill ("Going"/"Hosting") is 12px/600 #A5391C on #F6DED3, radius 14px.
- [ ] Community rows show role plus a request count in orange ("Admin · 3 requests" 13px/600 #A5391C) and a red count badge (12px/700, radius 11px, #E0344B).
- [ ] Background gradient: linear #F7D3BF 0%, #F5E0D4 22%, #F3ECE7 48%, #F0ECE9 70%. Dev peach is lighter and fades sooner.
- [ ] Missing cover images: final always shows a real image. Dev shows a grey placeholder tile (Harbor Lane Readers).

### 7.2 Home / My Links (empty) [P2]

- Note: Dev frame shows the My Links tab with no Links.
- Dev build: `ba/dev_home_mylinks.png`
- Figma: Not capturednot in Figma
- Final design: `ba/final_home.png`

Changes (current dev -> target):

- [ ] Dev "No Links yet - Tap Going or Maybe and it lands here" card + "Past Links >" tile. Final always shows your Links (Going/Hosting pills) and a "Past Links" white pill card (14px/700 #A5391C, radius 20px). Empty state is fine. Make sure Past Links is a white card, not a peach block.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @26,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] image @189,70 36x36 r 0px fit fill
- [ ] button @346,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "11" @374,67 20x17 Poppins 10px/700 #FFFFFF bg #E0344B r 9px border 2px #FFFFFF pad 0px 4px
- [ ] "My" @28,134 20x20 Poppins 13px/700 #111111
- [ ] button "Links" @52,134 34x20 Poppins 13px/700 #111111
- [ ] button "Communities" @100,134 90x20 Poppins 13px/600 #A8A29E
- [ ] button @28,164 276x68 Poppins 16px/400 #111111 bg #FFFFFF r 20px pad 8px gap 12px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] image @36,172 52x52 r 12px fit cover
- [ ] "Chill by the Pool" @100,175 121x23 Poppins 15px/600 #111111
- [ ] "Sun 2:00 PM" @100,201 121x20 Poppins 13px/400 #6B6B73
- [ ] "Going" @233,183 60x30 Poppins 12px/600 #A5391C bg #F6DED3 r 14px pad 6px 12px
- [ ] button @314,164 302x68 Poppins 16px/400 #111111 bg #FFFFFF r 20px pad 8px gap 12px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] image @322,172 52x52 r 12px fit cover
- [ ] "Rooftop Day Party" @386,175 137x23 Poppins 15px/600 #111111
- [ ] "Sat Dec 5 · 2:00 PM" @386,201 137x20 Poppins 13px/400 #6B6B73
- [ ] "What's going on" @28,252 141x23 Poppins 15px/600 #111111
- [ ] "in" @155,252 14x22 Poppins 15px/600 #111111
- [ ] button @174,252 97x23 Poppins 15px/700 #A5391C gap 3px
- [ ] "Inglewood" @174,252 81x23 Poppins 15px/700 #A5391C transition opacity, transform 0.18s, 0.18s
- [ ] @28,285 290x163 bg #FFFFFF r 20px pad 14px gap 10px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] button @42,299 34x34 Poppins 16px/400 #111111
- [ ] image @42,299 34x34 r 50% fit cover
- [ ] "JenniferL" @86,306 66x20 Poppins 14px/700 #111111
- [ ] "Jazz at the World Stage Thursday. Splitting a table, who's i" @42,343 262x55 Poppins 15px/600 #111111
- [ ] button @42,407 128x26 Poppins 16px/400 #111111 gap 8px
- [ ] @42,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @44,409 22x22 r 50% fit cover
- [ ] @60,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @62,409 22x22 r 50% fit cover
- [ ] @78,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @80,409 22x22 r 50% fit cover
- [ ] "Carla" @112,411 37x18 Poppins 13px/700 #111111
- [ ] "+4" @152,411 17x18 Poppins 13px/400 #8A7F78
- [ ] button @207,411 19x19 Poppins 16px/400 #111111
- [ ] button "3" @240,410 31x20 Poppins 13px/400 #111111 gap 4px
- [ ] button @285,411 19x19 Poppins 16px/400 #111111
- [ ] @330,285 290x163 bg #FFFFFF r 20px pad 14px gap 10px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] button @344,299 34x34 Poppins 16px/400 #111111
- [ ] image @344,299 34x34 r 50% fit cover
- [ ] "Dee" @388,306 27x20 Poppins 14px/700 #111111
- [ ] "Who's down for tacos in Leimert after work? 🌮" @344,343 262x55 Poppins 15px/600 #111111
- [ ] button @344,407 152x26 Poppins 16px/400 #111111 gap 8px
- [ ] @344,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @346,409 22x22 r 50% fit cover
- [ ] @362,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @364,409 22x22 r 50% fit cover
- [ ] @380,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @382,409 22x22 r 50% fit cover

### 7.3 Humans of JoinLinks intro [P3]

- Note: No dev screen: No dev equivalent found.
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_hoj.png`

Changes (current dev -> target):

- [ ] "We'll intro you to the feed so you can get tapped in." 3 questions with dropdown prompts, "See how it'll look", "Post my intro". No dev equivalent found.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Humans of JoinLinks" @113,74 188x28 Poppins 18px/600 #111111
- [ ] "We'll intro you to the feed so you can get tapped in." @28,122 358x55 Poppins 24px/800 #111111 ls -0.3px
- [ ] "Answer 3 quick ones. JoinLinks posts it about you for a week" @28,185 358x42 Poppins 14px/400 #6B6B73
- [ ] button "WHAT BROUGHT YOU TO LA?" @30,245 213x18 Poppins 12px/700 #8A7F78 ls 1px gap 6px
- [ ] textarea @28,269 358x66 Poppins 15px/400 #111111 bg #FFFFFF r 14px pad 12px 14px
- [ ] button "YOUR PERFECT SATURDAY?" @30,359 204x18 Poppins 12px/700 #8A7F78 ls 1px gap 6px
- [ ] textarea @28,383 358x66 Poppins 15px/400 #111111 bg #FFFFFF r 14px pad 12px 14px
- [ ] button "WHO SHOULD HIT YOU UP?" @30,473 199x18 Poppins 12px/700 #8A7F78 ls 1px gap 6px
- [ ] textarea @28,497 358x66 Poppins 15px/400 #111111 bg #FFFFFF r 14px pad 12px 14px
- [ ] button "See how it'll look" @28,581 358x50 Poppins 15px/600 #A5391C bg #F6DED3 r 25px pad 0px 22px gap 6px transition transform 0.15s
- [ ] button "Post my intro" @28,643 358x52 Poppins 15px/600 #FFFFFF bg #A5391C r 25px pad 0px 22px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 7.4 Your intro (people near you) [P3]

- Note: No dev screen: No dev equivalent found.
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_introcard.png`

Changes (current dev -> target):

- [ ] "Shows in People near you", text box "New to JL, looking for...", "Post my intro". No dev equivalent found.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Your intro" @162,74 89x28 Poppins 18px/600 #111111
- [ ] "Shows in People near you. People near you can say hi." @30,120 354x40 Poppins 13.5px/400 #6B6B73
- [ ] @30,174 354x165 bg #FFFFFF r 22px shadow rgba(0, 0, 0, 0.07) 0px 4px 18px 0px
- [ ] image @46,188 36x36 r 50% fit cover
- [ ] "Terence" @92,192 159x28 Poppins 18px/700 #111111
- [ ] "· Inglewood" @170,198 81x20 Poppins 14px/500 #8A7F78
- [ ] textarea @46,230 322x62 Poppins 15px/400 #111111 bg #F4F1EE r 12px pad 10px 12px
- [ ] button "Try a prompt or write your own" @46,303 191x19 Poppins 12.5px/400 #6B6B73
- [ ] button "Post my intro" @30,353 354x52 Poppins 15px/600 #FFFFFF bg #A5391C r 25px pad 0px 22px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

## Part 8: Feed, posts and stories

### 8.1 Story flow (picker, camera, editor, text styles, share, viewer) [P1]

- Note: Dev column shows the dev story viewer. Final column shows the editor; the picker, camera and viewer have their own rows (storyadd, stcam, story).
- Dev build: `ba/dev_story.png`
- Figma: `ba/figma_splash.png`
- Final design: `ba/final_v_stedit.png`

Changes (current dev -> target):

- [ ] Dev story creation is primitive. Tapping "+" on Your story only reached a plain-text "Use your camera" explainer, then the iOS camera prompt. There is no in-app picker, no editor, no text tool, no stickers and no share step to compare. I did not grant camera access on the simulator.
- [ ] Final flow, in order: (1) New story picker: full-bleed preview, "Recents v" + "Select", camera tile, 4-column grid, red "Next". (2) Camera: full-screen, white 64px shutter, flip, gallery thumb, X, flash. (3) Editor: photo with a radius of 26px on the bottom corners, back arrow, a top gradient (black 42% to 0 over 140px), draggable place sticker (white, #A5391C 14px/700 uppercase, radius 9px, pin icon), song sticker, and "Where you at?" (translucent white 8% pill) + "Your story" (white pill, avatar, orange 40px send circle) at the bottom. (4) Text tool: tap the photo for "Done" (17px/700 white) plus 5 caption styles and colors. (5) Share sheet and audience. (6) Upload bar on the feed. (7) Viewer.
- [ ] Caption styles in the final (JLcapStyles), which must be the exact set: Serif = Georgia italic 700 26px white; Orange = system 800 24px #F2A93B; Type = Courier New 700 21px white; Strong = Arial Black 900 24px uppercase, -0.3px tracking; Clean = system 700 24px white. All use text-shadow 0 1px 10px rgba(0,0,0,.5).
- [ ] Dev viewer is a different paradigm (see the story row): it must be rebuilt to the final viewer.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] @12,12 390x844 bg #000000
- [ ] @12,12 390x752 bgimg url("http://localhost:8799/jl/me1.jpg") r 0px 0px 26px 26px
- [ ] button @20,68 40x40 Poppins 16px/400 #111111
- [ ] button "Where you at?" @26,781 160x52 Poppins 14px/700 #FFFFFF bg #FFFFFF@0.08 r 26px pad 0px 16px gap 7px shadow rgba(255, 255, 255, 0.3) 0px 0px 0px 1px
- [ ] button @196,781 192x52 Poppins 15px/700 #111111 ls -0.1px bg #FFFFFF r 26px pad 0px 6px 0px 8px gap 14px shadow rgba(0, 0, 0, 0.45) 0px 6px 22px 0px, rgba(255, 255, 255, 0.5) 0px 0px
- [ ] "Your story" @204,789 124x36 Poppins 15px/700 #111111 ls -0.1px gap 10px
- [ ] image @204,789 36x36 r 18px fit cover
- [ ] @342,787 40x40 bg #A5391C r 20px shadow rgba(165, 57, 28, 0.4) 0px 3px 8px 0px
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 8.2 Feed [P1]

- Dev build: `ba/dev_feed.png`
- Figma: `ba/figma_feed.png`
- Final design: `ba/final_feed.png`

Changes (current dev -> target):

- [ ] Story rail: final shows Your story plus rings for communities, Links and people (Caribbean..., Young bLAck..., Chill by the Pool, Soundroom...). Dev shows only "Your story".
- [ ] Posts with a Link: final embeds a Link card in the post (thumbnail, title, date, orange "View" button on a light peach card). Dev posts are text only.
- [ ] Author rows need a verified/host badge, then "14h · Baldwin Hills" (time · neighborhood). Dev shows only "8w" with no place.
- [ ] Engagement row: final has a friend-faces stack + "JenniferL +7" on the left. Dev has none.
- [ ] "5 people are in. Make it a Link" nudge (13.5px/600 #A5391C) on posts with replies is missing in dev.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @26,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Feed" @187,75 41x26 Poppins 17px/800 #111111 ls -0.2px
- [ ] button @346,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "11" @374,67 20x17 Poppins 10px/700 #FFFFFF bg #E0344B r 9px border 2px #FFFFFF pad 0px 4px
- [ ] button @12,126 74x89 Poppins 16px/400 #111111 gap 5px
- [ ] image @16,128 67x67 r 50% fit cover
- [ ] "+" @60,172 28x28 Poppins 18px/600 #FFFFFF bg #A5391C r 14px border 3px #F0ECE9
- [ ] "Your story" @19,201 60x14 Poppins 12px/400 #111111
- [ ] button @96,126 74x89 Poppins 16px/400 #111111 gap 5px
- [ ] image @101,129 65x65 r 50% fit cover
- [ ] "Caribbean Heritage Festival" @96,201 74x14 Poppins 12px/400 #111111
- [ ] button @180,126 74x89 Poppins 16px/400 #111111 gap 5px
- [ ] image @185,129 65x65 r 50% fit cover
- [ ] "Young, bLAck, & Outside" @180,201 74x14 Poppins 12px/400 #111111
- [ ] button @264,126 74x89 Poppins 16px/400 #111111 gap 5px
- [ ] image @269,129 65x65 r 50% fit cover
- [ ] "Chill by the Pool" @264,201 74x14 Poppins 12px/400 #111111
- [ ] button @348,126 74x89 Poppins 16px/400 #111111 gap 5px
- [ ] image @353,129 65x65 r 50% fit cover
- [ ] "Soundroom:002 House Music" @348,201 74x14 Poppins 12px/400 #111111
- [ ] @28,237 358x60 bg #FFFFFF r 24px 24px 0px 0px pad 8px 8px 8px 10px gap 10px
- [ ] image @38,247 40x40 r 50% fit cover
- [ ] textarea @88,245 244x44 Poppins 15px/400 #111111 bg #ECEDF1 r 22px pad 11px 16px
- [ ] button @342,249 36x36 Poppins 16px/400 #111111 bg #A5391C@0.08 r 18px
- [ ] @28,297 358x41 bg #FFFFFF r 0px 0px 24px 24px pad 0px 0px 10px gap 6px shadow rgba(0, 0, 0, 0.05) 0px 8px 14px 0px
- [ ] button "About you" @40,297 89x31 Poppins 12.5px/600 #5C524C bg #FAF7F5 r 14px border 1px #EFE7E1 pad 5px 11px
- [ ] button "Anybody down?" @135,297 126x31 Poppins 12.5px/600 #5C524C bg #FAF7F5 r 14px border 1px #EFE7E1 pad 5px 11px
- [ ] button "Start the convo" @268,297 121x31 Poppins 12.5px/600 #5C524C bg #FAF7F5 r 14px border 1px #EFE7E1 pad 5px 11px
- [ ] @28,350 358x193 bg #FFFFFF@0.78 r 22px border 1px #A5391C@0.05 pad 14px 16px gap 10px shadow rgba(255, 255, 255, 0.8) 0px 1px 0px 0px inset, rgba(80, 40, 20, 0.07) backdrop blur(16px) saturate(1.3)
- [ ] image @45,366 42x42 r 50% fit cover
- [ ] "Erin Wilson" @97,365 89x24 Poppins 16px/600 #111111
- [ ] "2d" @97,392 15x18 Poppins 12px/400 #6B6B73
- [ ] "·" @116,392 3x18 Poppins 12px/400 #6B6B73
- [ ] "Bixby Knolls" @123,392 69x18 Poppins 12px/400 #6B6B73
- [ ] button @347,373 22x29 Poppins 16px/400 #111111
- [ ] "Craft Pass just crossed 500 members. Thank you to every sing" @45,419 324x70 Poppins 16px/400 #111111
- [ ] button @47,507 121x20 Poppins 13.5px/400 #6B6B73 gap 6px
- [ ] image @47,507 20x20 r 10px fit cover
- [ ] image @59,507 20x20 r 10px fit cover
- [ ] image @71,507 20x20 r 10px fit cover
- [ ] "+43" @97,507 71x20 Poppins 13.5px/400 #6B6B73
- [ ] "Jelani" @97,508 42x19 Poppins 13.5px/600 #111111
- [ ] button @245,507 21x21 Poppins 14px/400 #111111 gap 6px
- [ ] button @288,507 36x21 Poppins 14px/400 #111111 gap 6px
- [ ] "0" @315,507 9x21 Poppins 14px/400 #111111
- [ ] button @346,507 21x21 Poppins 14px/400 #111111 gap 6px
- [ ] @28,555 358x281 bg #FFFFFF@0.78 r 22px border 1px #A5391C@0.05 pad 14px 16px gap 10px shadow rgba(255, 255, 255, 0.8) 0px 1px 0px 0px inset, rgba(80, 40, 20, 0.07) backdrop blur(16px) saturate(1.3)
- [ ] image @45,571 42x42 r 50% fit cover
- [ ] "Carla MEd" @97,570 82x24 Poppins 16px/600 #111111
- [ ] "14h" @97,597 19x18 Poppins 12px/400 #6B6B73
- [ ] "·" @120,597 3x18 Poppins 12px/400 #6B6B73
- [ ] "Hawthorne" @127,597 66x18 Poppins 12px/400 #6B6B73
- [ ] button @347,578 22x29 Poppins 16px/400 #111111
- [ ] "So many great events this weekend. Inviting you out to my Su" @45,624 324x70 Poppins 16px/400 #111111
- [ ] @45,704 324x78 bg #FDF4EE r 18px border 1px #F5DCCB pad 10px gap 12px
- [ ] image @56,715 56x56 r 12px fit cover
- [ ] "Chill by the Pool" @124,720 158x23 Poppins 15px/700 #111111
- [ ] "Sun Dec 20th · 2pm" @124,746 158x20 Poppins 13px/400 #6B6B73
- [ ] button "View" @294,725 64x36 Poppins 13px/600 #FFFFFF bg #A5391C r 18px pad 0px 16px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] button @47,800 85x20 Poppins 13.5px/400 #6B6B73 gap 6px
- [ ] image @47,800 20x20 r 10px fit cover
- [ ] image @59,800 20x20 r 10px fit cover
- [ ] "+1" @85,800 47x20 Poppins 13.5px/400 #6B6B73
- [ ] "Simi" @85,801 30x19 Poppins 13.5px/600 #111111
- [ ] button @245,800 21x21 Poppins 14px/400 #111111 gap 6px
- [ ] button @288,800 36x21 Poppins 14px/400 #111111 gap 6px
- [ ] "0" @315,800 9x21 Poppins 14px/400 #111111
- [ ] button @346,800 21x21 Poppins 14px/400 #111111 gap 6px
- [ ] @28,848 358x509 bg #FFFFFF@0.78 r 22px border 1px #A5391C@0.05 pad 14px 16px gap 10px shadow rgba(255, 255, 255, 0.8) 0px 1px 0px 0px inset, rgba(80, 40, 20, 0.07) backdrop blur(16px) saturate(1.3)
- [ ] @28,760 358x70 bg #FFFFFF@0.6 r 35px border 1px #FFFFFF@0.75 pad 0px 10px shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] button @41,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] button @112,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] button @183,771 48x48 Poppins 16px/400 #111111
- [ ] @183,776 48x38 bg #A5391C r 19px shadow rgba(165, 57, 28, 0.4) 0px 4px 12px 0px
- [ ] button @234,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] button @305,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] image @324,779 30x30 r 15px fit cover
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

Polish later:

- [ ] Title "Feed" 17px/800. Story labels 12px/400 #111. Prompt chips 12.5px/600 #5C524C on #FAF7F5, radius 14px. Dev chips are orange text with a hairline border.
- [ ] Author name 16px/600, meta 12px/400 #6B6B73, "+6" 13.5px/400, name in faces row 13.5px/600.
- [ ] The "+" on Your story is 18px/600 white on #A5391C, radius 14px.
- [ ] Inbox icon and badge: same as Home.

### 8.3 New post composer [P1]

- Note: Dev captured Dec 14, read-only.
- Dev build: `ba/dev_compose.png`
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_compose.png`

Changes (current dev -> target):

- [ ] REMOVE the AI sparkle button from the dev compose tool row. Final tools are: photo, link, list/poll, "Boost" pill, "Inglewood" location pill. Dev tools are photo, link, poll and a sparkle (AI) icon. The sparkle must go.
- [ ] Dev has a "Promoting an event?" toggle. It is not in the final. Remove it. Final handles promotion with the orange "Boost" pill in the tool row.
- [ ] Final adds a location pill ("Inglewood" with pin) in the tool row. Missing in dev.
- [ ] Tool buttons: final uses small 28px pills/icons inline on a light row, with the Boost and location pills labeled. Dev uses 64px grey circles.
- [ ] Audience control "Everyone on JoinLinks v" exists in both. Final is a compact 13px/600 pill. Dev is a full-width grey bar at 17px.
- [ ] Avatar: final shows the user photo. Dev shows a purple initial circle (T on #EFE7FB). No purple anywhere; use photo or brand fallback.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] @12,12 390x104 bg #FFFFFF pad 54px 12px 6px
- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "New post" @152,74 84x28 Poppins 18px/600 #111111
- [ ] button "Post" @322,69 68x38 Poppins 13px/600 #FFFFFF bg #A5391C r 18px pad 0px 20px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] @12,116 390x724 bg #FFFFFF pad 12px 20px gap 12px
- [ ] image @32,128 44x44 r 50% fit cover
- [ ] textarea @88,128 294x150 Poppins 18px/400 #111111 pad 8px 2px 2px
- [ ] button @32,327 36x42 Poppins 16px/400 #111111 bg #F4F1EE r 21px
- [ ] button @76,327 36x42 Poppins 16px/400 #111111 bg #F4F1EE r 21px
- [ ] button @120,327 36x42 Poppins 16px/400 #111111 bg #F4F1EE r 21px
- [ ] button "Boost" @163,327 90x42 Poppins 13px/700 #A5391C bg #F4F1EE r 21px pad 0px 14px gap 6px
- [ ] button "Inglewood" @269,330 113x36 Poppins 13px/600 #111111 bg #F4F1EE r 18px pad 8px 12px gap 5px
- [ ] button @32,381 350x40 Poppins 16px/400 #111111 bg #F4F1EE r 20px pad 7px 12px 7px 7px gap 8px
- [ ] @39,388 26x26 bg #F6DED3 r 13px
- [ ] "Everyone on JoinLinks" @73,391 150x20 Poppins 13.5px/600 #111111
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 8.4 New post (photo picker) [P1]

- Note: No dev screen: Not opened in dev (would start a post).
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_newpost.png`

Changes (current dev -> target):

- [ ] Full-bleed photo preview, Recents grid, camera tile, "Next". Not opened in dev (would start a post).

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] @12,12 390x844 bg #000000
- [ ] button @28,68 28x35 Poppins 16px/400 #FFFFFF
- [ ] "New post" @148,73 80x26 Poppins 17px/700 #FFFFFF
- [ ] button "Next" @321,69 65x32 Poppins 14px/700 #FFFFFF bg #A5391C r 16px pad 0px 16px
- [ ] @12,115 390x300 bgimg url("http://localhost:8799/jl/me1.jpg")
- [ ] "Recents" @28,431 90x26 Poppins 17px/700 #FFFFFF gap 4px
- [ ] button "Select" @316,427 70x34 Poppins 13.5px/600 #FFFFFF bg #262628 r 16px pad 7px 14px
- [ ] button @12,471 96x96 Poppins 16px/400 #FFFFFF bg #1C1C1E
- [ ] button @110,471 96x96 Poppins 16px/400 #FFFFFF
- [ ] image @110,471 96x96 r 0px fit cover
- [ ] button @208,471 96x96 Poppins 16px/400 #FFFFFF
- [ ] image @208,471 96x96 r 0px fit cover
- [ ] @208,471 96x96 bg #FFFFFF@0.35
- [ ] button @306,471 96x96 Poppins 16px/400 #FFFFFF
- [ ] image @306,471 96x96 r 0px fit cover
- [ ] button @12,569 96x96 Poppins 16px/400 #FFFFFF
- [ ] image @12,569 96x96 r 0px fit cover
- [ ] button @110,569 96x96 Poppins 16px/400 #FFFFFF
- [ ] image @110,569 96x96 r 0px fit cover
- [ ] button @208,569 96x96 Poppins 16px/400 #FFFFFF
- [ ] image @208,569 96x96 r 0px fit cover
- [ ] button @306,569 96x96 Poppins 16px/400 #FFFFFF
- [ ] image @306,569 96x96 r 0px fit cover
- [ ] button @12,667 96x96 Poppins 16px/400 #FFFFFF
- [ ] image @12,667 96x96 r 0px fit cover
- [ ] button @110,667 96x96 Poppins 16px/400 #FFFFFF
- [ ] image @110,667 96x96 r 0px fit cover
- [ ] button @208,667 96x96 Poppins 16px/400 #FFFFFF
- [ ] image @208,667 96x96 r 0px fit cover
- [ ] button @306,667 96x96 Poppins 16px/400 #FFFFFF
- [ ] image @306,667 96x96 r 0px fit cover
- [ ] button @12,765 96x96 Poppins 16px/400 #FFFFFF
- [ ] image @12,765 96x96 r 0px fit cover
- [ ] button @110,765 96x96 Poppins 16px/400 #FFFFFF
- [ ] image @110,765 96x96 r 0px fit cover
- [ ] button @208,765 96x96 Poppins 16px/400 #FFFFFF
- [ ] image @208,765 96x96 r 0px fit cover
- [ ] button @306,765 96x96 Poppins 16px/400 #FFFFFF
- [ ] image @306,765 96x96 r 0px fit cover
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 8.5 Post detail [P1]

- Note: Dev captured Dec 14, read-only.
- Dev build: `ba/dev_postv.png`
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_postv.png`

Changes (current dev -> target):

- [ ] Dev post detail adds a "Southern California" location chip and a full-width grey "View my comment stats" button above the post. Neither is in the final. Remove both.
- [ ] Final: author row (avatar 44px, name 16px/600 with badge, "@erinwilson 12/3/2026 8pm"), body 16px, then like 4 / comment 2 / repost / share. Dev has no repost icon and no handle/date line.
- [ ] Replies: final shows threaded reply cards (avatar, name, date, "@Erin Wilson" orange mention, like / reply / repost / share) with "View 2 more replies". Dev shows "Be the first to comment".
- [ ] Composer: final is one pill "Reply to @erinwilson" with your avatar. Dev shows an emoji reaction row (8 emoji), a bordered input and a separate disabled "Post" button. Remove the emoji row and the separate Post button.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,24 42x44 Poppins 16px/400 #111111 r 22px
- [ ] button @348,24 42x44 Poppins 16px/400 #111111 r 22px
- [ ] button @30,76 52x52 Poppins 16px/400 #111111
- [ ] image @30,76 52x52 r 50% fit cover
- [ ] "Erin Wilson" @94,79 189x26 Poppins 17px/600 #111111 gap 5px
- [ ] "@erinwilson 12/3/2026 8pm" @94,105 189x20 Poppins 13.5px/400 #7A6E67
- [ ] "Thrifting on Melrose then brunch. Need 2 more." @30,142 354x51 Poppins 17px/400 #111111
- [ ] "4" @58,207 39x24 Poppins 15px/400 #4A4A52 gap 6px
- [ ] "2" @155,207 39x24 Poppins 15px/400 #4A4A52 gap 6px
- [ ] button @332,207 24x24 Poppins 16px/400 #111111
- [ ] @30,262 354x139 bg #FFFFFF r 20px pad 14px 16px 8px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] image @46,277 40x40 r 50% fit cover
- [ ] "Diion" @98,276 238x24 Poppins 16px/600 #111111 gap 5px
- [ ] "12/4/2026 8am" @98,300 238x18 Poppins 12px/400 #7A6E67
- [ ] "Pull up!!" @46,328 322x23 Poppins 16px/400 #111111
- [ ] "@Erin Wilson" @46,328 101x23 Poppins 16px/400 #A5391C
- [ ] button @316,365 24x24 Poppins 16px/400 #111111
- [ ] @66,411 318x139 bg #FFFFFF r 20px pad 14px 16px 8px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] image @82,425 40x40 r 50% fit cover
- [ ] "Kee" @134,425 202x24 Poppins 16px/600 #111111 gap 5px
- [ ] "12/3/2026 4pm" @134,449 202x18 Poppins 12px/400 #7A6E67
- [ ] "Same, let's go" @82,476 286x23 Poppins 16px/400 #111111
- [ ] "@Erin Wilson" @82,476 101x23 Poppins 16px/400 #A5391C
- [ ] "1" @104,513 35x24 Poppins 15px/400 #4A4A52 gap 6px
- [ ] button @322,513 24x24 Poppins 16px/400 #111111
- [ ] button "View 2 more replies" @70,559 163x20 Poppins 13.5px/600 #8A7F78 gap 8px
- [ ] button @12,775 390x81 Poppins 16px/400 #111111 bg #F5EEE9 border 1px 0px 0px #E3DCD6 pad 10px 14px 24px gap 10px
- [ ] image @26,790 38x38 r 50% fit cover
- [ ] "Reply to @erinwilson" @74,786 314x46 Poppins 15px/400 #8A7F78 bg #FFFFFF r 23px pad 0px 16px shadow rgba(80, 40, 20, 0.06) 0px 2px 10px 0px
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 8.6 Story camera [P1]

- Note: No dev screen: Not opened in dev.
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_stcam.png`

Changes (current dev -> target):

- [ ] Full-screen camera, white shutter, flip, gallery thumb. Not opened in dev.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] @12,12 390x844 bg #000000
- [ ] @12,56 390x682 bgimg url("http://localhost:8799/jl/me0.jpg") r 26px
- [ ] button @26,74 44x44 Poppins 16px/400 #111111
- [ ] button @185,74 44x44 Poppins 26px/600 #FFFFFF
- [ ] button @166,634 82x82 Poppins 16px/400 #111111 bg #FFFFFF r 50% border 5px #FFFFFF shadow rgba(255, 255, 255, 0.3) 0px 0px 0px 3px
- [ ] button @30,780 46x46 Poppins 16px/400 #111111 r 10px border 2px #FFFFFF
- [ ] image @32,782 42x42 r 0px fit cover
- [ ] button @338,780 46x46 Poppins 16px/400 #111111 bg #2C2C2E r 23px
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 8.7 Story editor [P1]

- Note: No dev screen: Not opened in dev.
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_stedit.png`

Changes (current dev -> target):

- [ ] Full-bleed photo, "Where you at?" and "Your story >" pills. Not opened in dev.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] @12,12 390x844 bg #000000
- [ ] @12,12 390x752 bgimg url("http://localhost:8799/jl/me1.jpg") r 0px 0px 26px 26px
- [ ] button @20,68 40x40 Poppins 16px/400 #111111
- [ ] button "Where you at?" @26,781 160x52 Poppins 14px/700 #FFFFFF bg #FFFFFF@0.08 r 26px pad 0px 16px gap 7px shadow rgba(255, 255, 255, 0.3) 0px 0px 0px 1px
- [ ] button @196,781 192x52 Poppins 15px/700 #111111 ls -0.1px bg #FFFFFF r 26px pad 0px 6px 0px 8px gap 14px shadow rgba(0, 0, 0, 0.45) 0px 6px 22px 0px, rgba(255, 255, 255, 0.5) 0px 0px
- [ ] "Your story" @204,789 124x36 Poppins 15px/700 #111111 ls -0.1px gap 10px
- [ ] image @204,789 36x36 r 18px fit cover
- [ ] @342,787 40x40 bg #A5391C r 20px shadow rgba(165, 57, 28, 0.4) 0px 3px 8px 0px
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 8.8 Story viewer [P1]

- Note: Dev captured Dec 14, read-only.
- Dev build: `ba/dev_story.png`
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_story.png`

Changes (current dev -> target):

- [ ] Dev story viewer is a TikTok-style viewer (right-side like 998 / comment 65 / repost / share column, caption overlay, "0 views" + "Share photo" pills, three-dot + X, "Everyone" audience label). Final story viewer: segmented progress bar at the top, poster name + time top-left, X top-right, full-bleed media, an attached Link card (flyer thumb, title, date, orange "View"), and a bottom bar with a "Send message" field, a heart and a share arrow.
- [ ] Remove the right-side engagement column, the "0 views" and "Share photo" pills and the audience label from the viewer.
- [ ] Linked community/Link pill: dev shows a white "San Diego Early Lane Swim" pill mid-screen. Final shows the attached Link as a card above the reply bar.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] @12,12 390x844 bg #000000
- [ ] image @12,62 390x704 r 14px fit cover
- [ ] "📍 Caribbean Heritage Festival" @73,265 267x37 Poppins 14px/700 #A5391C ls 0.2px uppercase bg #FFFFFF r 9px pad 8px 13px gap 6px shadow rgba(0, 0, 0, 0.18) 0px 2px 10px 0px
- [ ] "Slow down. You’re in the “good ole days” right now" @30,502 353x61 Georgia 26px/700 #FFFFFF
- [ ] @22,70 370x2 bg #FFFFFF r 1px
- [ ] image @24,83 32x32 r 50% fit cover
- [ ] "JenniferL" @64,89 65x21 Poppins 14px/600 #FFFFFF
- [ ] "2h" @136,89 17x21 Poppins 14px/400 #FFFFFF
- [ ] button "···" @326,82 34x34 Poppins 20px/700 #FFFFFF ls 1px
- [ ] button @368,83 26x33 Poppins 16px/400 #FFFFFF
- [ ] button @12,132 137x604 Poppins 16px/400 #111111
- [ ] button @149,132 254x604 Poppins 16px/400 #111111
- [ ] @24,700 366x60 bg #121214@0.4 r 18px border 1px #FFFFFF@0.22 pad 9px gap 10px backdrop blur(20px) saturate(1.6)
- [ ] image @34,710 40x40 r 10px fit cover
- [ ] "Caribbean Heritage Festival" @84,712 222x20 Poppins 13.5px/700 #FFFFFF
- [ ] "Sat Dec 19th · 11am" @84,732 222x17 Poppins 11.5px/400 #FFFFFF
- [ ] "View" @316,712 64x36 Poppins 13px/600 #FFFFFF bg #A5391C r 18px pad 0px 16px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] input @26,785 279x44 Poppins 14.5px/400 #FFFFFF r 22px border 1px #FFFFFF@0.55 pad 0px 18px
- [ ] button @319,791 26x33 Poppins 16px/400 #111111
- [ ] button @359,791 25x32 Poppins 16px/400 #111111
- [ ] @12,856 390x250 bg #D1D4DA pad 8px 4px 24px gap 9px transition transform 0.26s
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 8.9 New story (picker) [P1]

- Note: No dev screen: Not opened in dev.
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_storyadd.png`

Changes (current dev -> target):

- [ ] Same as New post picker with "New story" title. Not opened in dev.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] @12,12 390x844 bg #000000
- [ ] button @28,68 28x35 Poppins 16px/400 #FFFFFF
- [ ] "New story" @145,73 87x26 Poppins 17px/700 #FFFFFF
- [ ] button "Next" @321,69 65x32 Poppins 14px/700 #FFFFFF bg #A5391C r 16px pad 0px 16px
- [ ] @12,115 390x300 bgimg url("http://localhost:8799/jl/me1.jpg")
- [ ] "Recents" @28,431 90x26 Poppins 17px/700 #FFFFFF gap 4px
- [ ] button "Select" @316,427 70x34 Poppins 13.5px/600 #FFFFFF bg #262628 r 16px pad 7px 14px
- [ ] button @12,471 96x96 Poppins 16px/400 #FFFFFF bg #1C1C1E
- [ ] button @110,471 96x96 Poppins 16px/400 #FFFFFF
- [ ] image @110,471 96x96 r 0px fit cover
- [ ] button @208,471 96x96 Poppins 16px/400 #FFFFFF
- [ ] image @208,471 96x96 r 0px fit cover
- [ ] @208,471 96x96 bg #FFFFFF@0.35
- [ ] button @306,471 96x96 Poppins 16px/400 #FFFFFF
- [ ] image @306,471 96x96 r 0px fit cover
- [ ] button @12,569 96x96 Poppins 16px/400 #FFFFFF
- [ ] image @12,569 96x96 r 0px fit cover
- [ ] button @110,569 96x96 Poppins 16px/400 #FFFFFF
- [ ] image @110,569 96x96 r 0px fit cover
- [ ] button @208,569 96x96 Poppins 16px/400 #FFFFFF
- [ ] image @208,569 96x96 r 0px fit cover
- [ ] button @306,569 96x96 Poppins 16px/400 #FFFFFF
- [ ] image @306,569 96x96 r 0px fit cover
- [ ] button @12,667 96x96 Poppins 16px/400 #FFFFFF
- [ ] image @12,667 96x96 r 0px fit cover
- [ ] button @110,667 96x96 Poppins 16px/400 #FFFFFF
- [ ] image @110,667 96x96 r 0px fit cover
- [ ] button @208,667 96x96 Poppins 16px/400 #FFFFFF
- [ ] image @208,667 96x96 r 0px fit cover
- [ ] button @306,667 96x96 Poppins 16px/400 #FFFFFF
- [ ] image @306,667 96x96 r 0px fit cover
- [ ] button @12,765 96x96 Poppins 16px/400 #FFFFFF
- [ ] image @12,765 96x96 r 0px fit cover
- [ ] button @110,765 96x96 Poppins 16px/400 #FFFFFF
- [ ] image @110,765 96x96 r 0px fit cover
- [ ] button @208,765 96x96 Poppins 16px/400 #FFFFFF
- [ ] image @208,765 96x96 r 0px fit cover
- [ ] button @306,765 96x96 Poppins 16px/400 #FFFFFF
- [ ] image @306,765 96x96 r 0px fit cover
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 8.10 Boost a post (Put on) [P2]

- Note: No dev screen: Not reached in dev.
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_puton.png`

Changes (current dev -> target):

- [ ] "What do you want to Boost?" Post/Event/Community/You tabs, preview, When chips. Not reached in dev.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Boost" @181,74 51x28 Poppins 18px/600 #111111
- [ ] "What do you want to Boost?" @28,122 358x36 Poppins 24px/800 #111111 ls -0.3px
- [ ] "Up to 2,000 people near you see it in For You, marked Promot" @28,160 358x42 Poppins 14px/400 #6B6B73
- [ ] button "Post" @28,216 83x38 Poppins 13.5px/700 #FFFFFF bg #111111 r 12px pad 9px 4px
- [ ] button "Event" @117,216 83x38 Poppins 13.5px/700 #111111 bg #FFFFFF r 12px pad 9px 4px
- [ ] button "Community" @206,216 92x38 Poppins 13.5px/700 #111111 bg #FFFFFF r 12px pad 9px 4px
- [ ] button "You" @303,216 83x38 Poppins 13.5px/700 #111111 bg #FFFFFF r 12px pad 9px 4px
- [ ] button @28,268 120x144 Poppins 16px/400 #111111 bg #FFFFFF r 14px border 2px #111111
- [ ] image @30,270 116x74 r 0px fit cover
- [ ] "Anyone down for a rooftop day party Saturday? Thinking we pu" @38,358 100x30 Poppins 12px/700 #111111
- [ ] "40m" @38,388 100x16 Poppins 10.5px/400 #8A7F78
- [ ] "HOW IT'LL LOOK" @30,432 354x34 Poppins 13px/600 #6B6B73 ls 1.3px pad 14px 4px 0px
- [ ] @28,474 358x274 bg #FFFFFF r 20px pad 12px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] image @40,488 34x34 r 17px fit cover
- [ ] "Terence" @82,486 292x21 Poppins 14px/700 #111111
- [ ] "Inglewood" @82,507 292x17 Poppins 11.5px/400 #8A7F78
- [ ] "Anyone down for a rooftop day party Saturday? Thinking we pu" @40,532 334x39 Poppins 14px/400 #111111
- [ ] image @40,579 334x150 r 12px fit cover
- [ ] "WHEN" @30,765 354x34 Poppins 13px/600 #6B6B73 ls 1.3px pad 14px 4px 0px
- [ ] button @28,807 175x67 Poppins 16px/400 #111111 bg #FFFFFF r 14px border 2px #111111 pad 12px
- [ ] "This weekend" @42,821 147x21 Poppins 14px/700 #111111
- [ ] "Fri – Sun" @42,842 147x18 Poppins 12px/400 #8A7F78
- [ ] button @211,807 175x67 Poppins 16px/400 #111111 bg #FFFFFF r 14px border 2px #000000@0 pad 12px
- [ ] "Starting now" @225,821 147x21 Poppins 14px/700 #111111
- [ ] "Next 3 days" @225,842 147x18 Poppins 12px/400 #8A7F78
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

## Part 9: Discover

### 9.1 Discover / Links [P1]

- Dev build: `ba/dev_disc_links.png`
- Figma: `ba/figma_disc_links.png`
- Final design: `ba/final_disc_links.png`

Changes (current dev -> target):

- [ ] Tab pills: final uses three separate floating pills (13px/700, radius 20px). Active is white on #A5391C, inactive is #111 on white. Dev uses one grey segmented control with full-width cells.
- [ ] Today row: final always fills it (TONIGHT badge, bookmark, flyer card). Dev shows a "No Links in this window yet." empty row. Fall back to the next upcoming Links rather than showing an empty row.
- [ ] Add the "Our Picks" section with a SPONSORED tag (10.5px/800 #A5391C on #FBEDE6, radius 10px) and FEATURED cards. It is missing in dev.
- [ ] Card meta: final shows "Starting at Free" / "4 going" with a faces stack. Dev shows "0 going". Hide zero counts ("Be the first to go").
- [ ] First-run tour overlay (1 of 4) blocks the screen in dev. Final shows one onboarding sheet, not a 4-step coach mark on every tab.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @26,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Discover" @170,75 75x26 Poppins 17px/800 #111111 ls -0.2px
- [ ] button @346,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "11" @374,67 20x17 Poppins 10px/700 #FFFFFF bg #E0344B r 9px border 2px #FFFFFF pad 0px 4px
- [ ] @28,126 358x48 bg #FFFFFF r 24px pad 0px 16px gap 10px shadow rgba(80, 40, 20, 0.06) 0px 4px 14px 0px
- [ ] input @73,138 297x25 Poppins 15px/400 #111111 pad 1px 2px
- [ ] button "Links" @75,186 58x36 Poppins 13px/700 #FFFFFF bg #A5391C r 20px pad 8px 12px
- [ ] button "Communities" @141,186 115x36 Poppins 13px/700 #111111 bg #FFFFFF r 20px pad 8px 12px shadow rgba(80, 40, 20, 0.05) 0px 2px 8px 0px
- [ ] button "Venues" @265,186 74x36 Poppins 13px/700 #111111 bg #FFFFFF r 20px pad 8px 12px shadow rgba(80, 40, 20, 0.05) 0px 2px 8px 0px
- [ ] "Today" @28,248 60x25 Poppins 16.5px/700 #111111 ls 1.3px
- [ ] button "See more" @292,246 94x29 Poppins 12.5px/700 #A5391C bg #A5391C@0.09 r 14px pad 5px 8px 5px 11px gap 2px
- [ ] @28,285 230x306 r 20px shadow rgba(0, 0, 0, 0.2) 0px 10px 26px 0px
- [ ] image @28,285 230x306 r 0px fit cover
- [ ] "TONIGHT" @36,293 65x25 Poppins 10px/700 #FFFFFF bg #121214@0.4 r 10px border 1px #FFFFFF@0.22 pad 4px 9px backdrop blur(20px) saturate(1.6)
- [ ] button @222,293 28x28 Poppins 16px/400 #FFFFFF bg #121214@0.4 r 14px border 1px #FFFFFF@0.22 backdrop blur(20px) saturate(1.6)
- [ ] "Mingle and Plei IE Game Night" @30,600 226x17 Poppins 14px/700 #111111
- [ ] "Mon Dec 14th · 7pm" @30,619 226x18 Poppins 12px/400 #6B6B73
- [ ] "Starting at Free" @30,639 226x18 Poppins 12px/400 #8B8B93 gap 6px
- [ ] @270,285 230x306 r 20px shadow rgba(0, 0, 0, 0.2) 0px 10px 26px 0px
- [ ] image @270,285 230x306 r 0px fit cover
- [ ] "TONIGHT" @278,293 65x25 Poppins 10px/700 #FFFFFF bg #121214@0.4 r 10px border 1px #FFFFFF@0.22 pad 4px 9px backdrop blur(20px) saturate(1.6)
- [ ] "Caffeinated Fridays (Coworking)" @272,600 226x34 Poppins 14px/700 #111111
- [ ] "Mon Dec 14th · 9am" @272,636 226x18 Poppins 12px/400 #6B6B73
- [ ] "4 going" @272,656 226x21 Poppins 12px/400 #8B8B93 gap 6px
- [ ] @272,656 21x21 r 50% border 1.5px #FFFFFF
- [ ] image @274,657 18x18 r 50% fit cover
- [ ] @287,656 21x21 r 50% border 1.5px #FFFFFF
- [ ] image @289,657 18x18 r 50% fit cover
- [ ] @302,656 21x21 r 50% border 1.5px #FFFFFF
- [ ] image @304,657 18x18 r 50% fit cover
- [ ] "Our Picks" @28,697 91x25 Poppins 16.5px/700 #111111 ls 1.3px
- [ ] "SPONSORED" @299,698 87x22 Poppins 10.5px/800 #A5391C ls 0.5px bg #FBEDE6 r 10px pad 3px 9px
- [ ] button @28,732 300x190 Poppins 16px/400 #111111 r 20px
- [ ] image @28,732 300x190 r 0px fit cover
- [ ] "FEATURED" @38,742 75x22 Poppins 10.5px/800 #A5391C ls 0.5px bg #FFFFFF r 10px pad 3px 9px
- [ ] button @340,732 300x190 Poppins 16px/400 #111111 r 20px
- [ ] image @340,732 300x190 r 0px fit cover
- [ ] "FEATURED" @350,742 75x22 Poppins 10.5px/800 #A5391C ls 0.5px bg #FFFFFF r 10px pad 3px 9px
- [ ] @28,760 358x70 bg #FFFFFF@0.6 r 35px border 1px #FFFFFF@0.75 pad 0px 10px shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] button @41,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] button @112,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] button @183,771 48x48 Poppins 16px/400 #111111
- [ ] @183,776 48x38 bg #A5391C r 19px shadow rgba(165, 57, 28, 0.4) 0px 4px 12px 0px

Polish later:

- [ ] Section title 16.5px/700. "See more" 12.5px/700 #A5391C on rgba(165,57,28,.09), radius 14px.
- [ ] TONIGHT badge 10px/700 white on rgba(18,18,20,.4), radius 10px.
- [ ] Card title 14px/700, date 12px/400 #6B6B73, going line 12px/400 #8B8B93.

### 9.2 Discover / Communities [P1]

- Dev build: `ba/dev_disc_comm.png`
- Figma: `ba/figma_disc_comm.png`
- Final design: `ba/final_disc_comm.png`

Changes (current dev -> target):

- [ ] Final opens on "Trending" community cards (cover photo, avatar, name, 2-line blurb, member count, full-width "Join" button), then "Our Picks". Dev opens on a search-by-description bar, sort chips (All/Biggest/Newest/Comedy), "Your communities" and an empty state.
- [ ] Remove the second search bar ("Describe it, like...") and the back chevron row. Final has one search at the top.
- [ ] Remove the "Your communities" strip from Discover. It lives on Home and Profile.
- [ ] The "Nothing here yet / Start community" empty state should not show for an area that has communities. Dev says "That's everything in Los Angeles for now" with zero shown.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @26,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Discover" @170,75 75x26 Poppins 17px/800 #111111 ls -0.2px
- [ ] button @346,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "1" @377,67 17x17 Poppins 10px/700 #FFFFFF bg #E0344B r 9px border 2px #FFFFFF pad 0px 4px
- [ ] @28,126 358x48 bg #FFFFFF r 24px pad 0px 16px gap 10px shadow rgba(80, 40, 20, 0.06) 0px 4px 14px 0px
- [ ] input @73,138 297x25 Poppins 15px/400 #111111 pad 1px 2px
- [ ] button "Links" @75,186 58x36 Poppins 13px/700 #111111 bg #FFFFFF r 20px pad 8px 12px shadow rgba(80, 40, 20, 0.05) 0px 2px 8px 0px
- [ ] button "Communities" @141,186 115x36 Poppins 13px/700 #FFFFFF bg #A5391C r 20px pad 8px 12px
- [ ] button "Venues" @265,186 74x36 Poppins 13px/700 #111111 bg #FFFFFF r 20px pad 8px 12px shadow rgba(80, 40, 20, 0.05) 0px 2px 8px 0px
- [ ] "Trending" @28,248 87x25 Poppins 16.5px/700 #111111 ls 1.3px
- [ ] button "See more" @292,246 94x29 Poppins 12.5px/700 #A5391C bg #A5391C@0.09 r 14px pad 5px 8px 5px 11px gap 2px
- [ ] @28,285 232x294 bg #FFFFFF r 24px shadow rgba(0, 0, 0, 0.1) 0px 8px 24px 0px
- [ ] image @28,285 232x150 r 0px fit cover
- [ ] image @40,387 38x38 r 19px fit cover
- [ ] "Young, bLAck, & Outside" @40,445 208x17 Poppins 14px/700 #111111
- [ ] "Helping Black adults across LA make genuine friendships thro" @40,467 208x34 Poppins 12.5px/400 #5E5650
- [ ] "1.2k members" @40,507 208x18 Poppins 12px/400 #6B6B73
- [ ] button "Join" @40,531 208x36 Poppins 13px/600 #A5391C bg #F6DED3 r 18px pad 0px 16px gap 6px transition transform 0.15s
- [ ] @272,285 232x294 bg #FFFFFF r 24px shadow rgba(0, 0, 0, 0.1) 0px 8px 24px 0px
- [ ] image @272,285 232x150 r 0px fit cover
- [ ] image @284,387 38x38 r 19px fit cover
- [ ] "Black Living Single" @284,445 208x17 Poppins 14px/700 #111111
- [ ] "A safe space for thriving Black singles. No pressure. No mat" @284,467 208x34 Poppins 12.5px/400 #5E5650
- [ ] "951 members" @284,507 208x18 Poppins 12px/400 #6B6B73
- [ ] button "Join" @284,531 208x36 Poppins 13px/600 #A5391C bg #F6DED3 r 18px pad 0px 16px gap 6px transition transform 0.15s
- [ ] "Our Picks" @28,599 91x25 Poppins 16.5px/700 #111111 ls 1.3px
- [ ] "SPONSORED" @299,601 87x22 Poppins 10.5px/800 #A5391C ls 0.5px bg #FBEDE6 r 10px pad 3px 9px
- [ ] button @28,634 300x190 Poppins 16px/400 #111111 r 20px
- [ ] image @28,634 300x190 r 0px fit cover
- [ ] "FEATURED" @38,644 75x22 Poppins 10.5px/800 #A5391C ls 0.5px bg #FFFFFF r 10px pad 3px 9px
- [ ] "Young, bLAck, & Outside" @42,772 272x19 Poppins 16px/800 #FFFFFF
- [ ] "1.2k members · Outdoors" @42,793 272x19 Poppins 12.5px/400 #FFFFFF
- [ ] button @340,634 300x190 Poppins 16px/400 #111111 r 20px
- [ ] image @340,634 300x190 r 0px fit cover
- [ ] "FEATURED" @350,644 75x22 Poppins 10.5px/800 #A5391C ls 0.5px bg #FFFFFF r 10px pad 3px 9px
- [ ] "Black Living Single" @354,772 272x19 Poppins 16px/800 #FFFFFF
- [ ] "951 members · Networking" @354,793 272x19 Poppins 12.5px/400 #FFFFFF
- [ ] "Fitness" @28,846 69x25 Poppins 16.5px/700 #111111 ls 1.3px
- [ ] button "See more" @292,844 94x29 Poppins 12.5px/700 #A5391C bg #A5391C@0.09 r 14px pad 5px 8px 5px 11px gap 2px
- [ ] @28,760 358x70 bg #FFFFFF@0.6 r 35px border 1px #FFFFFF@0.75 pad 0px 10px shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] button @41,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] button @112,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] button @183,771 48x48 Poppins 16px/400 #111111
- [ ] @183,776 48x38 bg #A5391C r 19px shadow rgba(165, 57, 28, 0.4) 0px 4px 12px 0px
- [ ] button @234,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] button @305,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] image @324,779 30x30 r 15px fit cover
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

Polish later:

- [ ] Join button: peach (#F6DED3) with #A5391C text, full card width, radius about 20px.
- [ ] Member count 12px/400 grey under the blurb.

### 9.3 Discover / Marketplace (Venues) [P1]

- Note: Dev tab label is "Venues" in both. Final also says "Venues" for the pill.
- Dev build: `ba/dev_disc_venues.png`
- Figma: `ba/figma_disc_mkt.png`
- Final design: `ba/final_disc_mkt.png`

Changes (current dev -> target):

- [ ] The search placeholder changes per tab. Final: "Describe the venue or service you need". Dev keeps the generic search and adds a second "Describe what you're looking for" AI bar plus a "Marketplace" header with Venues/Services/Classes sub-tabs and a sliders button.
- [ ] Remove the stacked second tab row (Venues / Services / Classes) and the filters button. Final groups into themed rows ("Affordable", "Our Picks", "Birthdays", "Day parties", "Dinner parties", "Workshops") with "See all".
- [ ] Venue cards: final shows a real photo, a price pill ("Free"), the name and the neighborhood. Dev shows a grey placeholder with "LOS ANGELES" and a heart.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @26,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Discover" @170,75 75x26 Poppins 17px/800 #111111 ls -0.2px
- [ ] button @346,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "1" @377,67 17x17 Poppins 10px/700 #FFFFFF bg #E0344B r 9px border 2px #FFFFFF pad 0px 4px
- [ ] @28,126 358x48 bg #FFFFFF r 24px pad 0px 16px gap 10px shadow rgba(80, 40, 20, 0.06) 0px 4px 14px 0px
- [ ] input @73,138 297x25 Poppins 15px/400 #111111 pad 1px 2px
- [ ] button "Links" @75,186 58x36 Poppins 13px/700 #111111 bg #FFFFFF r 20px pad 8px 12px shadow rgba(80, 40, 20, 0.05) 0px 2px 8px 0px
- [ ] button "Communities" @141,186 115x36 Poppins 13px/700 #111111 bg #FFFFFF r 20px pad 8px 12px shadow rgba(80, 40, 20, 0.05) 0px 2px 8px 0px
- [ ] button "Venues" @265,186 74x36 Poppins 13px/700 #FFFFFF bg #A5391C r 20px pad 8px 12px
- [ ] "Affordable" @28,248 103x25 Poppins 16.5px/700 #111111 ls 1.3px
- [ ] button "See all" @310,246 76x29 Poppins 12.5px/700 #A5391C bg #A5391C@0.09 r 14px pad 5px 8px 5px 11px gap 2px
- [ ] @28,285 250x263 bg #FFFFFF r 24px shadow rgba(0, 0, 0, 0.1) 0px 8px 24px 0px
- [ ] image @28,285 250x180 r 0px fit cover
- [ ] "Free" @218,424 50x31 Poppins 12.5px/700 #FFFFFF bg #121214@0.4 r 12px border 1px #FFFFFF@0.22 pad 5px 10px backdrop blur(20px) saturate(1.6)
- [ ] "The Nursery Garden" @42,477 222x19 Poppins 15.5px/700 #111111
- [ ] "Hyde Park" @42,495 222x20 Poppins 13px/400 #6B6B73
- [ ] @290,285 250x263 bg #FFFFFF r 24px shadow rgba(0, 0, 0, 0.1) 0px 8px 24px 0px
- [ ] image @290,285 250x180 r 0px fit cover
- [ ] "Studio in Vermont Square" @304,477 222x19 Poppins 15.5px/700 #111111
- [ ] "Vermont Square" @304,495 222x20 Poppins 13px/400 #6B6B73
- [ ] "Our Picks" @28,567 91x25 Poppins 16.5px/700 #111111 ls 1.3px
- [ ] "SPONSORED" @299,569 87x22 Poppins 10.5px/800 #A5391C ls 0.5px bg #FBEDE6 r 10px pad 3px 9px
- [ ] button @28,602 300x190 Poppins 16px/400 #111111 r 20px
- [ ] image @28,602 300x190 r 0px fit cover
- [ ] "FEATURED" @38,612 75x22 Poppins 10.5px/800 #A5391C ls 0.5px bg #FFFFFF r 10px pad 3px 9px
- [ ] "Bombay Lounge" @42,740 272x19 Poppins 16px/800 #FFFFFF
- [ ] "Inglewood · From $200 / hour" @42,761 272x19 Poppins 12.5px/400 #FFFFFF
- [ ] button @340,602 300x190 Poppins 16px/400 #111111 r 20px
- [ ] image @340,602 300x190 r 0px fit cover
- [ ] "FEATURED" @350,612 75x22 Poppins 10.5px/800 #A5391C ls 0.5px bg #FFFFFF r 10px pad 3px 9px
- [ ] "House of Blume" @354,740 272x19 Poppins 16px/800 #FFFFFF
- [ ] "Inglewood · From $125 / hour" @354,761 272x19 Poppins 12.5px/400 #FFFFFF
- [ ] "Birthdays" @28,814 94x25 Poppins 16.5px/700 #111111 ls 1.3px
- [ ] button "See all" @310,812 76x29 Poppins 12.5px/700 #A5391C bg #A5391C@0.09 r 14px pad 5px 8px 5px 11px gap 2px
- [ ] @28,851 250x244 bg #FFFFFF r 24px shadow rgba(0, 0, 0, 0.1) 0px 8px 24px 0px
- [ ] image @28,851 250x180 r 0px fit cover
- [ ] @290,851 250x244 bg #FFFFFF r 24px shadow rgba(0, 0, 0, 0.1) 0px 8px 24px 0px
- [ ] image @290,851 250x180 r 0px fit cover
- [ ] @28,760 358x70 bg #FFFFFF@0.6 r 35px border 1px #FFFFFF@0.75 pad 0px 10px shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] button @41,767 68x56 Poppins 16px/400 #111111 gap 3px

Polish later:

- [ ] Section title 16.5px/700. "See all" pill matches "See more".
- [ ] Price pill: white text on dark translucent, bottom-right of the photo.

### 9.4 All Links (dark, full-screen flyer list) [P1]

- Note: Dev captured Dec 14, read-only.
- Dev build: `ba/dev_seeall.png`
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_links.png`

Changes (current dev -> target):

- [ ] Final "All Links" is a dark-mode list grouped by date with a big flyer card + "Get tickets starting at free" white pill and a floating Map pill. The closest dev screen is the "See more" list (shown), which is also dark. Match the final card: title 15px/700 white, organizer + date 12px grey, share and save icons right.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] @12,12 390x10166 bg #0B0A0A pad 0px 0px 120px
- [ ] button @26,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "All Links" @78,66 256x44 Poppins 15px/700 #FFFFFF bg #121214@0.4 r 22px border 1px #FFFFFF@0.22 gap 8px backdrop blur(20px) saturate(1.6)
- [ ] button @344,66 44x44 Poppins 16px/400 #111111 bg #F6DED3 r 22px
- [ ] button "Map" @163,698 88x42 Poppins 14px/700 #111111 bg #FFFFFF r 21px pad 0px 18px 0px 14px gap 6px shadow rgba(0, 0, 0, 0.35) 0px 6px 20px 0px
- [ ] "Friday, Sep 11" @139,148 137x32 Poppins 21px/700 #FFFFFF ls -0.2px
- [ ] @26,204 362x290 r 22px shadow rgba(0, 0, 0, 0.55) 0px 16px 40px 0px
- [ ] image @26,204 362x290 r 0px fit cover
- [ ] "Mingle and Plei IE Game Night" @30,508 324x22 Poppins 19px/700 #FFFFFF
- [ ] "Mingle and Plei" @30,534 324x20 Poppins 13.5px/400 #FFFFFF
- [ ] "Mon Dec 14th · 7pm · Inland Empire" @30,556 324x20 Poppins 13.5px/400 #FFFFFF
- [ ] button @364,512 20x27 Poppins 16px/400 #FFFFFF
- [ ] button @364,552 20x27 Poppins 16px/400 #FFFFFF
- [ ] button "Get tickets" @26,591 362x54 Poppins 16px/600 #111111 bg #FFFFFF r 27px pad 0px 22px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] "starting at free" @197,606 119x24 Poppins 16px/500 #111111
- [ ] @26,671 362x420 r 22px shadow rgba(0, 0, 0, 0.55) 0px 16px 40px 0px
- [ ] image @26,671 362x420 r 0px fit cover
- [ ] @28,760 358x70 bg #FFFFFF@0.6 r 35px border 1px #FFFFFF@0.75 pad 0px 10px shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] button @41,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] button @112,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] button @183,771 48x48 Poppins 16px/400 #111111
- [ ] @183,776 48x38 bg #A5391C r 19px shadow rgba(165, 57, 28, 0.4) 0px 4px 12px 0px
- [ ] button @234,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] button @305,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] image @324,779 30x30 r 15px fit cover
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 9.5 See all Links (grouped by date) [P1]

- Note: Dev captured Dec 14, read-only.
- Dev build: `ba/dev_seeall.png`
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_seeall.png`

Changes (current dev -> target):

- [ ] Dev "See more" (Popular this week) is close to the final structure: dark list, area dropdown, All / Popular / Free pills, a date strip, a "SATURDAY · NOV 21" header, flyer cards and a floating Map pill. Keep it.
- [ ] Header: final shows a back arrow + "Links" title + search icon on the LIGHT gradient. Dev shows a dark screen with a "Popular this week 🔥" pill title and an orange sliders button. Remove the sliders button (filters live in the pills).
- [ ] Date strip: final always starts with TODAY and shows every day (TODAY 14, FRI 18, SAT 19, SUN 20, MON 21, TUE 22, WED 23) in 32px square tiles. Dev shows only days that have Links (TUE 15, THU 17, SUN 20) as large pills.
- [ ] Section header: final uses "TONIGHT · DEC 14" in #A5391C 13px/800 with a hairline rule. Dev uses a 24px salmon header.
- [ ] Cards: final cards are about 150px tall with the title and "Thu 7:00 PM · Los Angeles" over the image, plus a heart (top-right white circle) and a THU tag. Dev cards are full-width squares with the title below and "0 going".

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Links" @184,74 45x28 Poppins 18px/600 #111111
- [ ] button @348,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] button "Inglewood" @28,120 134x36 Poppins 13.5px/700 #111111 bg #FFFFFF r 18px pad 0px 12px 0px 10px gap 6px shadow rgb(230, 222, 216) 0px 0px 0px 1.5px inset
- [ ] button "All" @170,120 52x36 Poppins 13.5px/700 #FFFFFF bg #A5391C r 18px pad 0px 17px
- [ ] button "Popular 🔥" @230,120 105x36 Poppins 13.5px/700 #111111 bg #FFFFFF r 18px pad 0px 17px shadow rgb(230, 222, 216) 0px 0px 0px 1.5px inset
- [ ] button "Free" @342,120 64x36 Poppins 13.5px/700 #111111 bg #FFFFFF r 18px pad 0px 17px shadow rgb(230, 222, 216) 0px 0px 0px 1.5px inset
- [ ] button @28,166 48x44 Poppins 16px/400 #111111 bg #FFFFFF r 12px gap 0px shadow rgb(230, 222, 216) 0px 0px 0px 1.5px inset
- [ ] "TODAY" @35,172 34x14 Poppins 9px/800 #111111 ls 0.4px
- [ ] "14" @45,185 14x20 Poppins 13px/800 #111111
- [ ] button @82,166 48x44 Poppins 16px/400 #111111 bg #FFFFFF r 12px gap 0px shadow rgb(230, 222, 216) 0px 0px 0px 1.5px inset
- [ ] "FRI" @99,172 15x14 Poppins 9px/800 #111111 ls 0.4px
- [ ] "18" @99,185 13x20 Poppins 13px/800 #111111
- [ ] button @136,166 48x44 Poppins 16px/400 #111111 bg #FFFFFF r 12px gap 0px shadow rgb(230, 222, 216) 0px 0px 0px 1.5px inset
- [ ] "SAT" @151,172 19x14 Poppins 9px/800 #111111 ls 0.4px
- [ ] "19" @154,185 13x20 Poppins 13px/800 #111111
- [ ] button @190,166 48x44 Poppins 16px/400 #111111 bg #FFFFFF r 12px gap 0px shadow rgb(230, 222, 216) 0px 0px 0px 1.5px inset
- [ ] "SUN" @204,172 20x14 Poppins 9px/800 #111111 ls 0.4px
- [ ] "20" @206,185 16x20 Poppins 13px/800 #111111
- [ ] button @244,166 48x44 Poppins 16px/400 #111111 bg #FFFFFF r 12px gap 0px shadow rgb(230, 222, 216) 0px 0px 0px 1.5px inset
- [ ] "MON" @256,172 23x14 Poppins 9px/800 #111111 ls 0.4px
- [ ] "21" @262,185 12x20 Poppins 13px/800 #111111
- [ ] button @298,166 48x44 Poppins 16px/400 #111111 bg #FFFFFF r 12px gap 0px shadow rgb(230, 222, 216) 0px 0px 0px 1.5px inset
- [ ] "TUE" @313,172 18x14 Poppins 9px/800 #111111 ls 0.4px
- [ ] "22" @315,185 15x20 Poppins 13px/800 #111111
- [ ] button @352,166 48x44 Poppins 16px/400 #111111 bg #FFFFFF r 12px gap 0px shadow rgb(230, 222, 216) 0px 0px 0px 1.5px inset
- [ ] "WED" @365,172 22x14 Poppins 9px/800 #111111 ls 0.4px
- [ ] "23" @368,185 15x20 Poppins 13px/800 #111111
- [ ] "TONIGHT · DEC 14" @30,224 163x28 Poppins 18px/800 #A5391C ls 0.6px
- [ ] @205,237 179x2 bg #A5391C r 1px
- [ ] @28,268 358x250 r 24px shadow rgba(80, 40, 20, 0.16) 0px 10px 26px 0px
- [ ] image @28,268 358x250 r 0px fit cover
- [ ] "THU" @40,280 47x30 Poppins 12px/800 #A5391C ls 0.3px bg #FFFFFF@0.92 r 14px pad 6px 11px
- [ ] @338,280 36x36 bg #FFFFFF@0.92 r 18px
- [ ] "INAYAH" @44,458 326x22 Poppins 18px/700 #FFFFFF
- [ ] "Thu 7:00 PM · Los Angeles" @44,484 326x20 Poppins 13px/400 #FFFFFF gap 5px
- [ ] @28,532 358x250 r 24px shadow rgba(80, 40, 20, 0.16) 0px 10px 26px 0px
- [ ] image @28,532 358x250 r 0px fit cover
- [ ] "THU" @40,544 47x30 Poppins 12px/800 #A5391C ls 0.3px bg #FFFFFF@0.92 r 14px pad 6px 11px
- [ ] @338,544 36x36 bg #FFFFFF@0.92 r 18px
- [ ] "Black Creative Meetup: Connect with a Working Director in Fi" @44,701 326x43 Poppins 18px/700 #FFFFFF
- [ ] "Thu 7:00 PM · Los Angeles" @44,748 326x20 Poppins 13px/400 #FFFFFF gap 5px
- [ ] @28,796 358x250 r 24px shadow rgba(80, 40, 20, 0.16) 0px 10px 26px 0px
- [ ] image @28,796 358x250 r 0px fit cover
- [ ] "THU" @40,808 47x30 Poppins 12px/800 #A5391C ls 0.3px bg #FFFFFF@0.92 r 14px pad 6px 11px
- [ ] @338,808 36x36 bg #FFFFFF@0.92 r 18px
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 9.6 Map view [P2]

- Note: No dev screen: No map view in dev.
- Dev build: Not capturednot in dev build
- Figma: `ba/figma_disc_links.png`
- Final design: `ba/final_v_map.png`

Changes (current dev -> target):

- [ ] List view / Map / Filter pills, flyer pins with name + price, bottom Link card with "Notify me". No map view in dev.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] @12,12 390x724 bg #E4ECE1
- [ ] button @26,170 179x40 Poppins 16px/400 #111111 bg #A5391C r 16px pad 4px 10px 4px 4px gap 7px shadow rgba(0, 0, 0, 0.3) 0px 4px 14px 0px
- [ ] image @30,177 26x26 r 8px fit cover
- [ ] "Leimert Park Block Party" @63,174 132x17 Poppins 11.5px/700 #FFFFFF
- [ ] "Free" @63,191 132x15 Poppins 10px/600 #FFFFFF@0.85
- [ ] button @144,108 179x40 Poppins 16px/400 #111111 bg #FFFFFF r 16px pad 4px 10px 4px 4px gap 7px shadow rgba(0, 0, 0, 0.18) 0px 4px 14px 0px
- [ ] image @148,115 26x26 r 8px fit cover
- [ ] "Mingle and Plei IE Game Night" @181,112 132x17 Poppins 11.5px/700 #111111
- [ ] "$0" @181,129 132x15 Poppins 10px/600 #8B8B93
- [ ] button @208,252 179x40 Poppins 16px/400 #111111 bg #FFFFFF r 16px pad 4px 10px 4px 4px gap 7px shadow rgba(0, 0, 0, 0.18) 0px 4px 14px 0px
- [ ] image @212,259 26x26 r 8px fit cover
- [ ] "Jazz Night at the World Stage" @245,256 132x17 Poppins 11.5px/700 #111111
- [ ] "$15" @245,273 132x15 Poppins 10px/600 #8B8B93
- [ ] button @42,342 179x40 Poppins 16px/400 #111111 bg #FFFFFF r 16px pad 4px 10px 4px 4px gap 7px shadow rgba(0, 0, 0, 0.18) 0px 4px 14px 0px
- [ ] image @46,349 26x26 r 8px fit cover
- [ ] "Caffeinated Fridays (Coworking)" @79,346 132x17 Poppins 11.5px/700 #111111
- [ ] "Free" @79,363 132x15 Poppins 10px/600 #8B8B93
- [ ] button @170,412 120x40 Poppins 16px/400 #111111 bg #FFFFFF r 16px pad 4px 10px 4px 4px gap 7px shadow rgba(0, 0, 0, 0.18) 0px 4px 14px 0px
- [ ] image @174,419 26x26 r 8px fit cover
- [ ] "Frequencies" @207,416 73x17 Poppins 11.5px/700 #111111
- [ ] "Free" @207,433 73x15 Poppins 10px/600 #8B8B93
- [ ] button @34,480 118x40 Poppins 16px/400 #111111 bg #FFFFFF r 16px pad 4px 10px 4px 4px gap 7px shadow rgba(0, 0, 0, 0.18) 0px 4px 14px 0px
- [ ] image @38,487 26x26 r 8px fit cover
- [ ] "Black Rocks" @71,484 71x17 Poppins 11.5px/700 #111111
- [ ] "Free" @71,501 71x15 Poppins 10px/600 #8B8B93
- [ ] button "List view" @26,67 114x40 Poppins 13.5px/700 #111111 bg #FFFFFF@0.6 r 22px border 1px #FFFFFF@0.75 pad 9px 15px gap 6px shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] "Map" @186,66 66x41 Poppins 14px/600 #111111 bg #FFFFFF@0.6 r 22px border 1px #FFFFFF@0.75 pad 9px 16px shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] button "Filter" @298,67 90x40 Poppins 13.5px/700 #111111 bg #FFFFFF@0.6 r 22px border 1px #FFFFFF@0.75 pad 9px 15px gap 6px shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] @24,536 366x96 bg #FFFFFF r 20px pad 10px gap 12px shadow rgba(0, 0, 0, 0.05) 0px 2px 12px 0px
- [ ] image @34,546 76x76 r 14px fit cover
- [ ] "Leimert Park Block Party" @122,554 150x38 Poppins 15px/700 #111111
- [ ] "Date TBD · Leimert Park" @122,595 150x20 Poppins 13px/400 #6B6B73
- [ ] button "Notify me" @284,566 96x36 Poppins 13px/600 #FFFFFF bg #A5391C r 18px pad 0px 16px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] @28,760 358x70 bg #FFFFFF@0.6 r 35px border 1px #FFFFFF@0.75 pad 0px 10px shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] button @41,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] button @112,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] button @183,771 48x48 Poppins 16px/400 #111111
- [ ] @183,776 48x38 bg #A5391C r 19px shadow rgba(165, 57, 28, 0.4) 0px 4px 12px 0px
- [ ] button @234,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] button @305,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] image @324,779 30x30 r 15px fit cover
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

## Part 10: Events, RSVP and tickets

### 10.1 Event page [P1]

- Dev build: `ba/dev_event.png`
- Figma: `ba/figma_event.png`
- Final design: `ba/final_event.png`

Changes (current dev -> target):

- [ ] RSVP bar: final pins a 3-button bar (Going / Maybe / Can't go, with emoji), which animates in (jlRbarIn: translateY 40px, scale .96 to 1). Dev shows "From $28.52" + a disabled grey "Get tickets" button. Get tickets must work, and free Links need the RSVP bar.
- [ ] Hero: final flyer is full-bleed, about 60% of the screen. Dev crops to about 25%.
- [ ] Date line: final reads "Saturday, Sep 19 · 7:00 to 10:00 PM" with start and end time, plus a TENTATIVE badge and "The host may still move this. RSVP and we tell you if it changes." when the date is tentative. Dev shows start only.
- [ ] Host row ("Host" + avatar) and guest faces sit under the date in final. Dev has no host or proof of who is going.
- [ ] Dev "When: Saturday, December 5, 2026 at 8:00 PM..." duplicates the date inside the description. Strip it.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] image @12,12 390x542 r 0px fit contain
- [ ] button @24,66 44x44 Poppins 16px/400 #111111 bg #FFFFFF@0.6 r 22px border 1px #FFFFFF@0.75 shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] button @294,66 44x44 Poppins 16px/400 #111111 bg #FFFFFF@0.6 r 22px border 1px #FFFFFF@0.75 shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] button @346,66 44x44 Poppins 16px/400 #111111 bg #FFFFFF@0.6 r 22px border 1px #FFFFFF@0.75 shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] @12,554 390x880 bg #F0ECE9 r 28px 28px 0px 0px pad 22px 20px 150px gap 14px
- [ ] "Soundroom:002 House Music" @32,576 350x71 Poppins 34px/800 #111111 ls -0.3px
- [ ] "Saturday, Sep 19 · 7:00 to 10:00 PM" @61,662 321x85 Poppins 15px/400 #111111
- [ ] "TENTATIVE" @61,686 74x19 Poppins 10.5px/800 #B0761F ls 0.4px bg #FBF0DC r 7px pad 2px 7px
- [ ] "The host may still move this. RSVP and we tell you if it cha" @61,708 321x39 Poppins 13px/400 #3A312C
- [ ] "Leimert Park" @66,761 237x43 Poppins 15px/400 #111111
- [ ] "Exact address shared after you RSVP" @66,784 237x20 Poppins 13px/400 #3A312C
- [ ] button @32,817 350x43 Poppins 15px/400 #111111 gap 12px
- [ ] image @32,818 40x40 r 50% fit cover
- [ ] "Ryzshaud" @84,817 74x43 Poppins 15px/600 #111111
- [ ] "Host" @84,840 74x20 Poppins 13px/600 #3A312C
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s
- [ ] @28,756 358x78 bg #FFFCF9@0.88 r 32px border 1px #EADBD0@0.9 pad 8px gap 8px shadow rgba(80, 40, 20, 0.18) 0px 10px 30px 0px backdrop blur(24px) saturate(1.4) anim jlRbarIn 0.5s cubic-bezier(0.2, 1.2, 0.4, 1)
- [ ] button "Going" @37,765 108x60 Poppins 13px/700 #1B1716 bg #FFFFFF r 22px border 1px #EADBD0 gap 3px shadow rgba(80, 40, 20, 0.12) 0px 2px 8px 0px transition transform, background, color, box-shadow 0.18s, 0.25s, 0.25s, 0.25s
- [ ] "🙌🏿" @80,773 22x22 Poppins 22px/700 #1B1716 transition transform 0.2s
- [ ] button "Maybe" @153,765 108x60 Poppins 13px/700 #1B1716 bg #FFFFFF r 22px border 1px #EADBD0 gap 3px shadow rgba(80, 40, 20, 0.12) 0px 2px 8px 0px transition transform, background, color, box-shadow 0.18s, 0.25s, 0.25s, 0.25s
- [ ] "🤔" @196,773 22x22 Poppins 22px/700 #1B1716 transition transform 0.2s
- [ ] button "Can't go" @269,765 108x60 Poppins 13px/700 #1B1716 bg #FFFFFF r 22px border 1px #EADBD0 gap 3px shadow rgba(80, 40, 20, 0.12) 0px 2px 8px 0px transition transform, background, color, box-shadow 0.18s, 0.25s, 0.25s, 0.25s
- [ ] "😔" @312,773 22x22 Poppins 22px/700 #1B1716 transition transform 0.2s

Polish later:

- [ ] Title 28px/800 in final. Dev title is a heavier system-looking font; use Poppins 800.
- [ ] Back / share / save are circular translucent buttons in both; final uses a white 60% blur.

### 10.2 RSVP confirmation [P1]

- Dev build: Not capturednot in dev build
- Figma: `ba/figma_rsvp.png`
- Final design: `ba/final_event_rsvp.png`

Changes (current dev -> target):

- [ ] Final: tapping Going plays a full-screen "You're in" moment (blurred flyer-mosaic background, JL logo pop, "You're in" / "Ticket saved in Tickets"), then opens a share sheet: event mini-card, Post to feed / Instagram Story / Copy link / Contacts, and "Send to" friend avatars.
- [ ] Not captured in dev. I did not RSVP on the dev backend, and Get tickets was disabled. Matt should confirm dev has any confirmation state; Nov builds had none.
- [ ] Motion spec: overlay jlcfIn (opacity .22s ease-out); card jlcfCard (translateY 14px, scale .92 to 1); logo jlcfPop (scale 0, rotate -20deg to 0); ring jlcfRing (scale 1 to 1.9, fade .6 to 0); backdrop blur(14px) saturate(1.2) on rgba(251,246,242,.72).

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] image @24,12 390x542 r 0px fit contain
- [ ] button @36,66 44x44 Poppins 16px/400 #111111 bg #FFFFFF@0.6 r 22px border 1px #FFFFFF@0.75 shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] button @306,66 44x44 Poppins 16px/400 #111111 bg #FFFFFF@0.6 r 22px border 1px #FFFFFF@0.75 shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] button @358,66 44x44 Poppins 16px/400 #111111 bg #FFFFFF@0.6 r 22px border 1px #FFFFFF@0.75 shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] @24,554 390x1032 bg #F0ECE9 r 28px 28px 0px 0px pad 22px 20px 150px gap 14px
- [ ] "Soundroom:002 House Music" @44,576 350x71 Poppins 34px/800 #111111 ls -0.3px
- [ ] "Saturday, Sep 19 · 7:00 to 10:00 PM" @73,662 321x85 Poppins 15px/400 #111111
- [ ] "TENTATIVE" @73,686 74x19 Poppins 10.5px/800 #B0761F ls 0.4px bg #FBF0DC r 7px pad 2px 7px
- [ ] "The host may still move this. RSVP and we tell you if it cha" @73,708 321x39 Poppins 13px/400 #3A312C
- [ ] "Leimert Park" @78,761 205x43 Poppins 15px/400 #111111
- [ ] "Address: shared in the Link chat" @78,784 205x20 Poppins 13px/400 #3A312C
- [ ] button @44,817 350x43 Poppins 15px/400 #111111 gap 12px
- [ ] image @44,818 40x40 r 50% fit cover
- [ ] "Ryzshaud" @96,817 74x43 Poppins 15px/600 #111111
- [ ] "Host" @96,840 74x20 Poppins 13px/600 #3A312C
- [ ] "You're going. Invite your people." @77,70 260x43 Poppins 14px/500 #FFFFFF bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s
- [ ] @84,772 246x62 bg #FFFCF9@0.88 r 32px border 1px #EADBD0@0.9 pad 6px gap 8px shadow rgba(80, 40, 20, 0.18) 0px 10px 30px 0px backdrop blur(24px) saturate(1.4)
- [ ] button "✓ You're going" @83,777 248x51 Poppins 15px/700 #A5391C bg #FFFFFF r 24px border 1px #EADBD0 pad 0px 20px gap 8px shadow rgba(80, 40, 20, 0.2) 0px 8px 22px 0px anim jlRpick 0.45s cubic-bezier(0.2, 1.5, 0.4, 1) transition transform, background, color, box-shadow 0.18s, 0.25s, 0.25s, 0.25s
- [ ] "· Change" @235,791 74x25 Poppins 15px/600 #8A7F78

Polish later:

- [ ] Button press: jlRpick 0.9 to 1.06 to 1 scale. Emoji jlEm 0.4 to 1.45 to 1 with a wiggle.

### 10.3 Check in guests [P1]

- Note: No dev screen: Needs a hosted Link in dev.
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_checkin.png`

Changes (current dev -> target):

- [ ] QR scanner box "Point at the guest's QR code", "0 checked in - Rooftop Day Party · 38 expected", "Scan a ticket", "Guest list". Needs a hosted Link in dev.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Check in" @167,74 79x28 Poppins 18px/600 #111111
- [ ] @28,126 358x260 bg #111111 r 24px
- [ ] @122,171 170x170 r 18px border 3px #FFFFFF@0.9 shadow rgba(0, 0, 0, 0.35) 0px 0px 0px 2000px
- [ ] "Point at the guest's QR code" @28,353 358x20 Poppins 13px/400 #FFFFFF
- [ ] "0 checked in" @28,402 358x39 Poppins 26px/700 #111111
- [ ] "Rooftop Day Party · 38 expected" @28,441 358x20 Poppins 13px/400 #6B6B73
- [ ] button "Scan a ticket" @28,477 358x50 Poppins 15px/600 #FFFFFF bg #A5391C r 25px pad 0px 22px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] button "Guest list" @28,535 358x50 Poppins 15px/600 #111111 bg #ECEDF1 r 25px pad 0px 22px gap 6px transition transform 0.15s
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 10.4 Checkout [P1]

- Note: No dev screen: Dev "Get tickets" was disabled, so it could not be reached.
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_checkout.png`

Changes (current dev -> target):

- [ ] Needs a ticketed Link. Dev "Get tickets" was disabled, so it could not be reached.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Get tickets" @158,74 97x28 Poppins 18px/600 #111111
- [ ] image @28,122 56x56 r 14px fit cover
- [ ] "Oh My Gourd, It's Fall!" @96,127 290x24 Poppins 16px/700 #111111
- [ ] "Sat Sep 26th · 12pm · Los Angeles" @96,154 290x20 Poppins 13px/400 #6B6B73
- [ ] @28,194 358x183 bg #FFFFFF@0.78 r 20px border 1px #A5391C@0.06 shadow rgba(255, 255, 255, 0.7) 0px 1px 0px 0px inset, rgba(80, 40, 20, 0.06) backdrop blur(16px) saturate(1.3)
- [ ] "Free RSVP" @45,203 155x24 Poppins 16px/400 #111111
- [ ] "Free" @45,227 155x20 Poppins 13px/400 #6B6B73
- [ ] button "−" @214,209 32x32 Poppins 18px/400 #111111 bg #ECEDF1 r 16px
- [ ] "0" @258,213 16x24 Poppins 16px/700 #111111
- [ ] button "+" @286,209 32x32 Poppins 18px/400 #111111 bg #ECEDF1 r 16px
- [ ] "General Admission" @45,264 155x24 Poppins 16px/400 #111111
- [ ] "$26.25" @45,288 155x20 Poppins 13px/400 #6B6B73
- [ ] "all in" @91,290 27x16 Poppins 11.5px/400 #6B6B73
- [ ] button "−" @214,269 32x32 Poppins 18px/400 #111111 bg #ECEDF1 r 16px
- [ ] "0" @258,273 16x24 Poppins 16px/700 #111111
- [ ] button "+" @286,269 32x32 Poppins 18px/400 #111111 bg #ECEDF1 r 16px
- [ ] "VIP 🔒" @45,324 208x24 Poppins 16px/400 #111111
- [ ] "$63 · needs a code" @45,348 208x20 Poppins 13px/400 #6B6B73
- [ ] "all in" @72,350 27x16 Poppins 11.5px/400 #6B6B73
- [ ] button "Enter code" @267,328 102x36 Poppins 13px/600 #A5391C bg #F6DED3 r 18px pad 0px 16px gap 6px transition transform 0.15s
- [ ] button @28,387 358x43 Poppins 16px/400 #111111 bg #FFFFFF r 20px pad 10px gap 12px shadow rgba(0, 0, 0, 0.05) 0px 2px 12px 0px
- [ ] "Add a coupon code" @38,397 308x23 Poppins 15px/600 #A5391C
- [ ] @28,446 358x98 bg #FFFFFF r 18px pad 14px 16px
- [ ] "Subtotal" @44,464 55x21 Poppins 13px/400 #6B6B73
- [ ] "$0.00" @332,464 38x21 Poppins 14px/400 #111111
- [ ] "Total" @44,504 44x26 Poppins 17px/700 #111111
- [ ] "$0.00" @321,504 49x26 Poppins 17px/700 #111111
- [ ] @28,559 358x44 bg #FDF0E8 r 14px pad 12px 14px gap 8px
- [ ] "Up to 24 hrs before the event" @68,571 258x20 Poppins 13.5px/400 #111111
- [ ] "Refunds:" @68,572 61x19 Poppins 13.5px/700 #111111
- [ ] "Email for your tickets" @32,615 350x20 Poppins 13px/700 #6B6B73
- [ ] @28,641 358x58 bg #FFFFFF r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] input @77,657 292x25 Poppins 15px/400 #111111 pad 1px 2px
- [ ] "Your tickets and any updates from the host go here too." @32,705 350x18 Poppins 12px/400 #6B6B73
- [ ] button @32,736 22x22 Poppins 13px/400 #6B6B73 r 6px border 2px #C9C9CF
- [ ] "I agree to the terms of service and privacy policy." @64,736 318x39 Poppins 13px/400 #6B6B73
- [ ] "Pick a ticket" @28,793 358x50 Poppins 15px/600 #FFFFFF bg #A5391C r 25px pad 0px 22px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 10.5 Ticket detail [P1]

- Note: No dev screen: The dev account has no tickets.
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_ticket.png`

Changes (current dev -> target):

- [ ] Renders the Tickets empty state without a ticket id. The dev account has no tickets.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Tickets" @175,74 65x28 Poppins 18px/600 #111111
- [ ] "Tickets you buy or RSVP to show up here." @12,116 390x208 Poppins 14px/400 #6B6B73 pad 60px 30px 40px
- [ ] "No tickets yet" @151,240 112x23 Poppins 16px/700 #111111
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 10.6 Tickets [P2]

- Dev build: `ba/dev_tickets.png`
- Figma: Not capturednot in Figma
- Final design: `ba/final_tickets.png`

Changes (current dev -> target):

- [ ] Remove the "Wallet - Your JoinLinks balance, read only" row from the Tickets screen. Final Tickets is just the empty state or the ticket list.
- [ ] Menu label in final is "My Tickets".

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Tickets" @175,74 65x28 Poppins 18px/600 #111111
- [ ] "Tickets you buy or RSVP to show up here." @12,116 390x208 Poppins 14px/400 #6B6B73 pad 60px 30px 40px
- [ ] "No tickets yet" @151,240 112x23 Poppins 16px/700 #111111
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

Polish later:

- [ ] Empty state: ticket icon, "No tickets yet" bold, sub "Tickets you buy or RSVP to show up here." It matches dev.

### 10.7 Boost a Link [P2]

- Note: No dev screen: Not in the dev menu; it is reached from Hosting tools > Boost this Link, which needs a hosted Link (the test account hosts none).
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_boost.png`

Changes (current dev -> target):

- [ ] Where LA/IE/SD/All SoCal, How long 1 day/3 days/1 week, Budget $10/$25/$50, reach estimate "About 2,200 people", "Boost for $25", Stripe note. Not in the dev menu; it is reached from Hosting tools > Boost this Link, which needs a hosted Link (the test account hosts none).

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Boost" @181,74 51x28 Poppins 18px/600 #111111
- [ ] @12,116 390x724 bg #F4F1EE pad 8px 16px 40px
- [ ] @28,124 358x76 bg #FFFFFF r 18px pad 10px gap 12px
- [ ] image @38,134 56x56 r 12px fit cover
- [ ] "Your Link" @106,151 270x19 Poppins 15px/700 #111111
- [ ] "WHERE" @32,218 350x18 Poppins 12px/700 #8B8B93 ls 1px
- [ ] button @28,244 84x74 Poppins 16px/400 #111111 bg #FFFFFF r 16px border 2px #A5391C pad 12px 6px
- [ ] "LA" @36,269 68x23 Poppins 15px/700 #111111
- [ ] button @120,244 84x74 Poppins 16px/400 #111111 bg #FFFFFF r 16px border 2px #000000@0 pad 12px 6px
- [ ] "IE" @128,269 68x23 Poppins 15px/700 #111111
- [ ] button @211,244 84x74 Poppins 16px/400 #111111 bg #FFFFFF r 16px border 2px #000000@0 pad 12px 6px
- [ ] "SD" @219,269 68x23 Poppins 15px/700 #111111
- [ ] button @303,244 84x74 Poppins 16px/400 #111111 bg #FFFFFF r 16px border 2px #000000@0 pad 12px 6px
- [ ] "All SoCal" @311,258 68x46 Poppins 15px/700 #111111
- [ ] "HOW LONG" @32,336 350x18 Poppins 12px/700 #8B8B93 ls 1px
- [ ] button @28,361 114x68 Poppins 16px/400 #111111 bg #FFFFFF r 16px border 2px #000000@0 pad 12px 6px
- [ ] "1 day" @36,384 98x23 Poppins 15px/700 #111111
- [ ] button @150,361 114x68 Poppins 16px/400 #111111 bg #FFFFFF r 16px border 2px #A5391C pad 12px 6px
- [ ] "3 days" @158,375 98x23 Poppins 15px/700 #111111
- [ ] "ends day of" @158,398 98x17 Poppins 11.5px/400 #6B6B73
- [ ] button @272,361 114x68 Poppins 16px/400 #111111 bg #FFFFFF r 16px border 2px #000000@0 pad 12px 6px
- [ ] "1 week" @280,384 98x23 Poppins 15px/700 #111111
- [ ] "BUDGET" @32,447 350x18 Poppins 12px/700 #8B8B93 ls 1px
- [ ] button @28,473 114x51 Poppins 16px/400 #111111 bg #FFFFFF r 16px border 2px #000000@0 pad 12px 6px
- [ ] "$10" @36,487 98x23 Poppins 15px/700 #111111
- [ ] button @150,473 114x51 Poppins 16px/400 #111111 bg #FFFFFF r 16px border 2px #A5391C pad 12px 6px
- [ ] "$25" @158,487 98x23 Poppins 15px/700 #111111
- [ ] button @272,473 114x51 Poppins 16px/400 #111111 bg #FFFFFF r 16px border 2px #000000@0 pad 12px 6px
- [ ] "$50" @280,487 98x23 Poppins 15px/700 #111111
- [ ] @28,542 358x74 bg #FFFFFF r 18px pad 14px 16px gap 10px
- [ ] "About 2,200 people" @76,556 294x24 Poppins 16px/700 #111111
- [ ] "will see it in For You, labeled Promoted" @76,583 294x19 Poppins 12.5px/400 #6B6B73
- [ ] button "Boost for $25" @28,632 358x52 Poppins 15px/600 #FFFFFF bg #A5391C r 25px pad 0px 22px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] "Paid with Stripe. Pauses and refunds what's left if people r" @28,692 358x35 Poppins 12px/400 #6B6B73
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 10.8 Past Links [P2]

- Note: Dev captured Dec 14, read-only.
- Dev build: `ba/dev_pastlinks.png`
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_pastlinks.png`

Changes (current dev -> target):

- [ ] Header and sub copy match. Dev never finished loading (spinner) for the test account. Final rows: 44px flyer thumb, title 14px/700, "Sat Nov 21 · Leimert Park" 12px grey, status line in #A5391C ("Went · 3 photos", "Hosted · 42 checked in"), chevron.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Past Links" @162,74 90x28 Poppins 18px/600 #111111
- [ ] "Everything you went to or hosted. Tap one to see photos and " @28,120 358x39 Poppins 13px/400 #6B6B73 pad 0px 4px
- [ ] @28,169 358x82 bg #FFFFFF r 18px pad 10px gap 12px
- [ ] image @38,181 58x58 r 14px fit cover
- [ ] "Vinyl Night" @108,179 240x23 Poppins 15px/700 #111111
- [ ] "Sat Nov 21 · Leimert Park" @108,202 240x19 Poppins 12.5px/400 #6B6B73
- [ ] "Went · 3 photos" @108,223 240x18 Poppins 12px/600 #A5391C
- [ ] @28,261 358x82 bg #FFFFFF r 18px pad 10px gap 12px
- [ ] image @38,272 58x58 r 14px fit cover
- [ ] "Frequencies" @108,271 240x23 Poppins 15px/700 #111111
- [ ] "Fri Nov 13 · Los Angeles" @108,294 240x19 Poppins 12.5px/400 #6B6B73
- [ ] "Went" @108,315 240x18 Poppins 12px/600 #A5391C
- [ ] @28,352 358x82 bg #FFFFFF r 18px pad 10px gap 12px
- [ ] image @38,364 58x58 r 14px fit cover
- [ ] "Angels Day Party" @108,362 240x23 Poppins 15px/700 #111111
- [ ] "Sat Nov 7 · Inglewood" @108,385 240x19 Poppins 12.5px/400 #6B6B73
- [ ] "Hosted · 42 checked in" @108,406 240x18 Poppins 12px/600 #A5391C
- [ ] @28,444 358x82 bg #FFFFFF r 18px pad 10px gap 12px
- [ ] image @38,455 58x58 r 14px fit cover
- [ ] "Caffeinated Fridays" @108,454 240x23 Poppins 15px/700 #111111
- [ ] "Fri Oct 30 · Culver City" @108,477 240x19 Poppins 12.5px/400 #6B6B73
- [ ] "Went" @108,498 240x18 Poppins 12px/600 #A5391C
- [ ] @28,535 358x82 bg #FFFFFF r 18px pad 10px gap 12px
- [ ] image @38,547 58x58 r 14px fit cover
- [ ] "Black Rocks Climb" @108,545 240x23 Poppins 15px/700 #111111
- [ ] "Sun Oct 25 · Hawthorne" @108,568 240x19 Poppins 12.5px/400 #6B6B73
- [ ] "Went · 1 photo" @108,589 240x18 Poppins 12px/600 #A5391C
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 10.9 Boosted confirmation [P2]

- Note: No dev screen: Not reached in dev.
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_puton_done.png`

Changes (current dev -> target):

- [ ] Black sparkle badge, "You're On", Seen by / Taps / Hellos tiles, "See it in the feed". Not reached in dev.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Boosted" @170,74 75x28 Poppins 18px/600 #111111
- [ ] @165,146 84x84 bg #111111 r 42px
- [ ] "You're On 🔥" @32,246 350x39 Poppins 26px/800 #111111
- [ ] "Your post is live in people's feeds near you through Sunday." @32,291 350x43 Poppins 14.5px/400 #6B6B73
- [ ] @28,364 114x78 bg #FFFFFF r 16px pad 14px
- [ ] "0" @42,378 86x33 Poppins 22px/800 #111111
- [ ] "Seen by" @42,411 86x18 Poppins 12px/400 #6B6B73
- [ ] @150,364 114x78 bg #FFFFFF r 16px pad 14px
- [ ] "0" @164,378 86x33 Poppins 22px/800 #111111
- [ ] "Taps" @164,411 86x18 Poppins 12px/400 #6B6B73
- [ ] @272,364 114x78 bg #FFFFFF r 16px pad 14px
- [ ] "0" @286,378 86x33 Poppins 22px/800 #111111
- [ ] "Hellos" @286,411 86x18 Poppins 12px/400 #6B6B73
- [ ] "We'll ping you as people see it. Check back here anytime." @12,442 390x66 Poppins 12.5px/400 #6B6B73 pad 14px 24px
- [ ] button "See it in the feed" @28,508 358x50 Poppins 15px/600 #FFFFFF bg #111111 r 25px pad 0px 22px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 10.10 Refund requests [P2]

- Note: No dev screen: Needs host.
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_refunds.png`

Changes (current dev -> target):

- [ ] Empty state "No refund requests". Needs host.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Refunds" @170,74 75x28 Poppins 18px/600 #111111
- [ ] "When a guest asks for their money back it lands here." @12,116 390x227 Poppins 14px/400 #6B6B73 pad 60px 30px 40px
- [ ] "No refund requests" @129,238 156x23 Poppins 16px/700 #111111
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 10.11 Link stats [P2]

- Note: No dev screen: Needs host.
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_stats.png`

Changes (current dev -> target):

- [ ] 6 tiles (Views, Saves, Shares, Going, Maybe, Joined your community), insight card, "Boost this Link". Needs host.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Stats" @184,74 47x28 Poppins 18px/600 #111111
- [ ] "Rooftop Day Party" @12,116 390x34 Poppins 13px/400 #6B6B73 pad 4px 20px 10px
- [ ] @28,150 174x108 bg #FFFFFF r 20px pad 14px gap 2px shadow rgba(0, 0, 0, 0.05) 0px 2px 12px 0px
- [ ] "842" @42,164 146x39 Poppins 26px/700 #111111 ls -0.5px
- [ ] "Views" @42,205 146x20 Poppins 13px/600 #111111
- [ ] "people opened it" @42,226 146x18 Poppins 12px/400 #6B6B73
- [ ] @212,150 174x108 bg #FFFFFF r 20px pad 14px gap 2px shadow rgba(0, 0, 0, 0.05) 0px 2px 12px 0px
- [ ] "96" @226,164 146x39 Poppins 26px/700 #111111 ls -0.5px
- [ ] "Saves" @226,205 146x20 Poppins 13px/600 #111111
- [ ] "bookmarked it" @226,226 146x18 Poppins 12px/400 #6B6B73
- [ ] @28,268 174x108 bg #FFFFFF r 20px pad 14px gap 2px shadow rgba(0, 0, 0, 0.05) 0px 2px 12px 0px
- [ ] "54" @42,282 146x39 Poppins 26px/700 #111111 ls -0.5px
- [ ] "Shares" @42,323 146x20 Poppins 13px/600 #111111
- [ ] "sent it to someone" @42,344 146x18 Poppins 12px/400 #6B6B73
- [ ] @212,268 174x108 bg #FFFFFF r 20px pad 14px gap 2px shadow rgba(0, 0, 0, 0.05) 0px 2px 12px 0px
- [ ] "39" @226,282 146x39 Poppins 26px/700 #111111 ls -0.5px
- [ ] "Going" @226,323 146x20 Poppins 13px/600 #111111
- [ ] "said yes" @226,344 146x18 Poppins 12px/400 #6B6B73
- [ ] @28,386 174x128 bg #FFFFFF r 20px pad 14px gap 2px shadow rgba(0, 0, 0, 0.05) 0px 2px 12px 0px
- [ ] "18" @42,400 146x39 Poppins 26px/700 #111111 ls -0.5px
- [ ] "Maybe" @42,441 146x20 Poppins 13px/600 #111111
- [ ] "undecided" @42,462 146x18 Poppins 12px/400 #6B6B73
- [ ] @212,386 174x128 bg #FFFFFF r 20px pad 14px gap 2px shadow rgba(0, 0, 0, 0.05) 0px 2px 12px 0px
- [ ] "23" @226,400 146x39 Poppins 26px/700 #111111 ls -0.5px
- [ ] "Joined your community" @226,441 146x39 Poppins 13px/600 #111111
- [ ] "from this Link" @226,482 146x18 Poppins 12px/400 #6B6B73
- [ ] @28,527 358x91 bg #FDF4EE r 20px pad 14px 16px
- [ ] "6% of people who opened it said yes" @44,541 326x21 Poppins 14px/700 #B0764F
- [ ] "A clearer flyer and a start time in the title usually moves " @44,565 326x39 Poppins 13px/400 #6B6B73
- [ ] button "Boost this Link" @28,634 358x50 Poppins 15px/600 #A5391C bg #F6DED3 r 25px pad 0px 22px gap 6px transition transform 0.15s
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 10.12 Text your guests [P2]

- Note: No dev screen: Needs host.
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_textguests.png`

Changes (current dev -> target):

- [ ] WHO GETS IT radio list (Going 27, Early Bird 14...), MESSAGE templates (Reminder / Address / Running late / Date), counter 73/300, "Also post it in the Link chat". Needs host.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Text your guests" @132,74 150x28 Poppins 18px/600 #111111
- [ ] "WHO GETS IT" @32,126 350x34 Poppins 13px/600 #6B6B73 ls 1.3px pad 14px 4px 0px
- [ ] @28,172 358x347 bg #FFFFFF@0.78 r 20px border 1px #A5391C@0.06 shadow rgba(255, 255, 255, 0.7) 0px 1px 0px 0px inset, rgba(80, 40, 20, 0.06) backdrop blur(16px) saturate(1.3)
- [ ] button @29,173 356x56 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 14px
- [ ] "Going" @95,188 112x24 Poppins 16px/500 #111111
- [ ] "27" @221,190 112x20 Poppins 13px/400 #6B6B73
- [ ] @347,189 22x22 r 11px shadow rgb(217, 210, 205) 0px 0px 0px 2px inset
- [ ] button @29,229 356x56 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 14px
- [ ] "Early Bird" @95,244 112x24 Poppins 16px/500 #111111
- [ ] "14" @221,246 112x20 Poppins 13px/400 #6B6B73
- [ ] @347,245 22x22 r 11px shadow rgb(217, 210, 205) 0px 0px 0px 2px inset
- [ ] button @29,285 356x65 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 14px
- [ ] "General Admission" @95,293 112x48 Poppins 16px/500 #111111
- [ ] "9" @221,307 112x20 Poppins 13px/400 #6B6B73
- [ ] @347,306 22x22 r 11px shadow rgb(217, 210, 205) 0px 0px 0px 2px inset
- [ ] button @29,350 356x56 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 14px
- [ ] "VIP" @95,365 112x24 Poppins 16px/500 #111111
- [ ] "7" @221,367 112x20 Poppins 13px/400 #6B6B73
- [ ] @347,366 22x22 r 11px shadow rgb(217, 210, 205) 0px 0px 0px 2px inset
- [ ] button @29,406 356x56 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 14px
- [ ] "Maybe" @95,421 112x24 Poppins 16px/500 #111111
- [ ] "43" @221,423 112x20 Poppins 13px/400 #6B6B73
- [ ] @347,422 22x22 r 11px shadow rgb(217, 210, 205) 0px 0px 0px 2px inset
- [ ] button @29,462 356x56 Poppins 16px/400 #111111 pad 8px 16px gap 14px
- [ ] "Everyone" @95,478 112x24 Poppins 16px/700 #111111
- [ ] "70" @221,480 112x20 Poppins 13px/400 #6B6B73
- [ ] @347,479 22x22 bg #A5391C r 11px
- [ ] "MESSAGE" @32,541 350x34 Poppins 13px/600 #6B6B73 ls 1.3px pad 14px 4px 0px
- [ ] @28,586 358x195 bg #FFFFFF r 20px pad 14px gap 10px
- [ ] button "Reminder" @42,600 86x33 Poppins 12.5px/600 #A5391C bg #F6DED3 r 14px pad 7px 12px
- [ ] button "Address" @134,600 76x33 Poppins 12.5px/600 #6B6B73 bg #F4F1EE r 14px pad 7px 12px
- [ ] button "Running late" @216,600 105x33 Poppins 12.5px/600 #6B6B73 bg #F4F1EE r 14px pad 7px 12px
- [ ] button "Date changed" @327,600 114x33 Poppins 12.5px/600 #6B6B73 bg #F4F1EE r 14px pad 7px 12px
- [ ] textarea "Hey! Rooftop Day Party is Sat Dec 5 · 2:00 PM. Can't wait to" @42,643 330x96 Poppins 15px/400 #111111 bg #FFFFFF pad 2px
- [ ] "73/300" @42,749 330x18 Poppins 12px/400 #6B6B73
- [ ] @28,793 358x125 bg #FFFFFF@0.78 r 20px border 1px #A5391C@0.06 shadow rgba(255, 255, 255, 0.7) 0px 1px 0px 0px inset, rgba(80, 40, 20, 0.06) backdrop blur(16px) saturate(1.3)
- [ ] button @29,794 356x123 Poppins 16px/400 #111111 pad 8px 16px gap 14px
- [ ] "Also post it in the Link chat" @95,802 114x48 Poppins 16px/400 #111111
- [ ] "Pinned at the top as the latest update" @95,850 114x59 Poppins 13px/400 #6B6B73
- [ ] "On" @223,845 114x20 Poppins 13px/400 #6B6B73
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

## Part 11: Create and hosting

### 11.1 Create a Link (the + button) [P1]

- Note: In both builds, the + button opens straight into Create a Link (final short-circuits the action menu).
- Dev build: `ba/dev_create_link.png`
- Figma: `ba/figma_create_link.png`
- Final design: `ba/final_create_link.png`

Changes (current dev -> target):

- [ ] Mode switcher: final puts a black pill at the BOTTOM (LINK / COMMUNITY / VENUE, uppercase, swipeable left/right) with a one-time hint bubble: "Make a Link, start a community, or list your venue". Dev puts a top segmented bar reading Link / Community / Marketplace.
- [ ] Rename the third mode "Marketplace" to "Venue".
- [ ] Flyer area: final opens on a sample cover photo with "Drafts" (left) and "Upload flyer" (right) pills on it. Dev opens on an empty dashed grey box with "Add a flyer" + "Change flyer".
- [ ] Date and Time come prefilled (next Saturday 7:00 PM, "Starts" label). Dev fields are blank.
- [ ] Location: final has one "Venue or address" field + "Make it virtual" + "Need a space? Book a venue". Dev lacks "Book a venue".
- [ ] Add the cost field ("Cost, if any (pay at the spot, like $30)") on RSVP mode. Dev is missing it in the first fold.
- [ ] Close button: final is a circular translucent X over the photo. Dev has an X inside the top bar.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] @12,12 390x1131 bg #F0ECE9
- [ ] image @12,12 390x300 r 0px fit cover
- [ ] button @24,66 44x44 Poppins 16px/400 #111111 bg #FFFFFF@0.6 r 22px border 1px #FFFFFF@0.75 shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] button "Drafts" @26,229 65x41 Poppins 12.5px/700 #FFFFFF bg #121214@0.4 r 22px border 1px #FFFFFF@0.22 pad 10px 12px backdrop blur(20px) saturate(1.6)
- [ ] button "Upload flyer" @256,231 132x40 Poppins 13px/600 #FFFFFF bg #121214@0.4 r 20px border 1px #FFFFFF@0.22 pad 9px 14px gap 6px backdrop blur(20px) saturate(1.6)
- [ ] @12,284 390x859 bg #F4F1EE r 28px 28px 0px 0px pad 20px 16px 40px gap 10px
- [ ] input @28,304 358x51 Poppins 26px/700 #111111 border 0px 0px 1.5px #111111 pad 0px 4px 10px
- [ ] @28,365 358x50 bg #FFFFFF r 24px border 1px #EFE4DD pad 4px gap 2px shadow rgba(80, 40, 20, 0.05) 0px 2px 8px 0px
- [ ] button "RSVP" @33,370 78x40 Poppins 14px/700 #FFFFFF bg #A5391C r 20px pad 0px 12px
- [ ] button "Sell tickets" @113,370 118x40 Poppins 14px/600 #5E554F r 20px pad 0px 12px
- [ ] button "Outside tickets" @233,370 148x40 Poppins 14px/600 #5E554F r 20px pad 0px 12px
- [ ] button @28,425 358x58 Poppins 15px/400 #111111 bg #FFFFFF r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] "Sat, Dec 19, 2026" @79,442 290x24 Poppins 16px/400 #111111
- [ ] button @28,493 358x58 Poppins 15px/400 #111111 bg #FFFFFF r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] "7:00 PM" @79,510 242x24 Poppins 16px/400 #111111
- [ ] "Starts" @333,512 36x19 Poppins 12.5px/400 #6B6B73
- [ ] button "End time" @34,559 75x20 Poppins 13px/600 #A5391C gap 4px
- [ ] "Not locked in?" @171,559 90x20 Poppins 13px/400 #8B8B93
- [ ] button "Tentative" @267,559 62x20 Poppins 13px/600 #A5391C
- [ ] "or" @336,559 13x20 Poppins 13px/400 #8B8B93
- [ ] button "TBD" @355,559 25x20 Poppins 13px/600 #A5391C
- [ ] @28,588 358x60 bg #FFFFFF r 18px border 1px #DDD6D0 shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] @29,589 356x58 bg #FFFFFF pad 0px 16px gap 12px
- [ ] input @79,606 290x25 Poppins 15px/400 #111111 pad 1px 2px
- [ ] button "Make it virtual" @28,654 123x20 Poppins 13px/600 #A5391C pad 0px 6px gap 4px
- [ ] button "Need a space? Book a venue" @28,680 218x20 Poppins 13px/600 #A5391C pad 0px 6px gap 4px
- [ ] @28,709 358x92 bg #FFFFFF r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] textarea @79,710 290x90 Poppins 15px/400 #111111 pad 14px 0px
- [ ] @28,811 358x58 bg #FFFFFF r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] input @79,828 290x25 Poppins 15px/400 #111111 pad 1px 2px
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s
- [ ] "Make a Link, start a community, or list your venue" @89,717 236x56 Poppins 13px/500 #5E554F ls -0.1px bg #FFFFFF r 14px pad 10px 16px shadow rgba(60, 30, 15, 0.08) 0px 1px 2px 0px, rgba(60, 30, 15, 0.18) 0px 8px anim mcIn, mcBob 0.38s, 3.2s cubic-bezier(0.2, 0.9, 0.3, 1.15), ease-in-out
- [ ] @83,787 249x41 bg #181310@0.92 r 22px pad 4px gap 2px shadow rgba(255, 255, 255, 0.08) 0px 0px 0px 0.5px inset, rgba(0, 0, 0, 0.24) backdrop blur(12px)
- [ ] button "LINK" @87,791 57x33 Poppins 11.5px/800 #111111 ls 0.9px bg #FFFFFF r 18px pad 8px 14px shadow rgba(0, 0, 0, 0.25) 0px 1px 3px 0px transition background, color 0.2s, 0.2s
- [ ] button "COMMUNITY" @146,791 110x33 Poppins 11.5px/650 #FFFFFF@0.62 ls 0.9px r 18px pad 8px 14px transition background, color 0.2s, 0.2s
- [ ] button "VENUE" @257,791 70x33 Poppins 11.5px/650 #FFFFFF@0.62 ls 0.9px r 18px pad 8px 14px transition background, color 0.2s, 0.2s

Polish later:

- [ ] Sticky pill appears with a 1.1s left-right nudge (500ms delay), and the hint fades out after 3.5s (opacity .4s).
- [ ] "Name your Link" placeholder is a large grey 800-weight title. RSVP / Sell tickets / Outside tickets are segmented, active RSVP white on #A5391C.
- [ ] "+ End time" and "Not locked in? Tentative or TBD" sit on the SAME line in final. They are two lines in dev.
- [ ] Dev field labels have a red left icon AND a grey right icon. Final has only the left icon plus an inline "Starts" label.

### 11.2 Create a Community [P1]

- Dev build: `ba/dev_create_comm.png`
- Figma: `ba/figma_create_comm.png`
- Final design: `ba/final_create_comm.png`

Changes (current dev -> target):

- [ ] Cover: final shows a real group photo with the logo circle overlapping bottom-left, plus "+ Add logo" and "Change cover". Dev shows an empty dashed "Add a cover" box.
- [ ] Area field placeholder: final reads "Area or college, like Inglewood or USC". Dev reads "Area, like South LA" with a "Choose" button. Add college support.
- [ ] Interest chips: final shows a short set (Outdoors, Game Night, Faith, Fitness, Nightlife, Networking, Food...) with "Just the basics for now" copy. Dev shows 22+ chips in a long wrap.
- [ ] Primary action: final has a full-width sticky "Start community" button above the mode pill. Dev shows no visible CTA in the first fold.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] @12,116 390x792 bg #F0ECE9 pad 14px 16px 40px gap 10px
- [ ] button @28,130 358x160 Poppins 16px/400 #111111 r 22px
- [ ] image @28,130 358x160 r 0px fit cover
- [ ] button @42,254 84x84 Poppins 16px/400 #111111 bg #E6E2DE r 42px border 4px #F4F1EE
- [ ] button "Add logo" @138,311 76x20 Poppins 13px/600 #A5391C gap 4px
- [ ] button "Change cover" @230,311 110x20 Poppins 13px/600 #A5391C gap 4px
- [ ] input @28,348 358x48 Poppins 24px/700 #111111 pad 6px 4px
- [ ] @28,406 358x58 bg #FFFFFF r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] input @79,423 290x25 Poppins 15px/400 #111111 pad 1px 2px
- [ ] @28,474 358x92 bg #FFFFFF r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] textarea @79,475 290x90 Poppins 15px/400 #111111 pad 14px 0px
- [ ] "WHAT'S IT ABOUT" @28,576 358x34 Poppins 13px/600 #6B6B73 ls 1.3px pad 14px 4px 0px
- [ ] button "Outdoors" @28,620 95x39 Poppins 14px/500 #111111 bg #ECEDF1 r 24px pad 9px 15px
- [ ] button "Game Night" @131,620 115x39 Poppins 14px/500 #111111 bg #ECEDF1 r 24px pad 9px 15px
- [ ] button "Faith" @254,620 65x39 Poppins 14px/500 #111111 bg #ECEDF1 r 24px pad 9px 15px
- [ ] button "Fitness" @28,667 79x39 Poppins 14px/500 #111111 bg #ECEDF1 r 24px pad 9px 15px
- [ ] button "Nightlife" @115,667 88x39 Poppins 14px/500 #111111 bg #ECEDF1 r 24px pad 9px 15px
- [ ] button "Networking" @211,667 110x39 Poppins 14px/500 #111111 bg #ECEDF1 r 24px pad 9px 15px
- [ ] button "Food" @28,714 65x39 Poppins 14px/500 #111111 bg #ECEDF1 r 24px pad 9px 15px
- [ ] button "Art" @101,714 50x39 Poppins 14px/500 #111111 bg #ECEDF1 r 24px pad 9px 15px
- [ ] button "Music" @159,714 71x39 Poppins 14px/500 #111111 bg #ECEDF1 r 24px pad 9px 15px
- [ ] button "+ More" @238,714 78x39 Poppins 14px/700 #A5391C r 24px pad 9px 15px shadow rgb(230, 201, 188) 0px 0px 0px 1.5px inset
- [ ] "Just the basics for now. Next we'll help you invite people, " @28,763 358x39 Poppins 13px/400 #6B6B73 pad 0px 4px
- [ ] button "Start community" @28,818 358x50 Poppins 15px/600 #FFFFFF bg #A5391C r 25px pad 0px 22px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s
- [ ] "Make a Link, start a community, or list your venue" @89,717 236x56 Poppins 13px/500 #5E554F ls -0.1px bg #FFFFFF r 14px pad 10px 16px shadow rgba(60, 30, 15, 0.08) 0px 1px 2px 0px, rgba(60, 30, 15, 0.18) 0px 8px anim mcIn, mcBob 0.38s, 3.2s cubic-bezier(0.2, 0.9, 0.3, 1.15), ease-in-out
- [ ] @83,787 249x41 bg #181310@0.92 r 22px pad 4px gap 2px shadow rgba(255, 255, 255, 0.08) 0px 0px 0px 0.5px inset, rgba(0, 0, 0, 0.24) backdrop blur(12px)
- [ ] button "LINK" @87,791 57x33 Poppins 11.5px/650 #FFFFFF@0.62 ls 0.9px r 18px pad 8px 14px transition background, color 0.2s, 0.2s
- [ ] button "COMMUNITY" @146,791 110x33 Poppins 11.5px/800 #111111 ls 0.9px bg #FFFFFF r 18px pad 8px 14px shadow rgba(0, 0, 0, 0.25) 0px 1px 3px 0px transition background, color 0.2s, 0.2s
- [ ] button "VENUE" @257,791 70x33 Poppins 11.5px/650 #FFFFFF@0.62 ls 0.9px r 18px pad 8px 14px transition background, color 0.2s, 0.2s

Polish later:

- [ ] "WHAT IT'S ABOUT" label is uppercase, small, letter-spaced grey.
- [ ] Chips are borderless light pills in final. Dev chips match closely; reduce the count.

### 11.3 Hosting tools [P1]

- Dev build: `ba/dev_hosting.png`
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_hosting.png`

Changes (current dev -> target):

- [ ] Final opens on the Link you host (cover thumb "Rooftop Day Party · Sat Dec 5th · 2pm") with tools under it: Text your guests, Show guest list (toggle), Tickets, Sales, Stats, Check in guests, Refunds, Payouts, Boost this Link ($50 · top of Home for 3 days). Dev has an "Organizing / This Link" segmented control, "Host a Link to see your tools." and a long generic list (Edit Link, Team, Guest contacts, Share to a community...).
- [ ] Add the inline "Show guest list" toggle (final: orange iOS switch).
- [ ] Remove Edit Link, Team, Guest contacts and Share to a community from this list. They are not in the final tool list.
- [ ] Final also has a "Hosting" overview screen (hostall): stat tiles "1 Link / 38 going / $1,240 to pay out", a Payouts row and "Your Links". Dev has no overview.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Hosting tools" @147,74 119x28 Poppins 18px/600 #111111
- [ ] @28,126 358x96 bg #FFFFFF r 20px pad 10px gap 12px shadow rgba(0, 0, 0, 0.05) 0px 2px 12px 0px
- [ ] image @38,136 76x76 r 14px fit cover
- [ ] "Rooftop Day Party" @126,153 250x19 Poppins 15px/700 #111111
- [ ] "Sat Dec 5th · 2pm" @126,175 250x20 Poppins 13px/400 #6B6B73
- [ ] @28,236 358x565 bg #FFFFFF@0.78 r 20px border 1px #A5391C@0.06 shadow rgba(255, 255, 255, 0.7) 0px 1px 0px 0px inset, rgba(80, 40, 20, 0.06) backdrop blur(16px) saturate(1.3)
- [ ] button @29,237 356x61 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 14px
- [ ] "Text your guests" @95,245 242x24 Poppins 16px/700 #111111
- [ ] "Reminders, address, day-of updates" @95,269 242x20 Poppins 13px/400 #6B6B73
- [ ] "Show guest list" @95,306 198x24 Poppins 16px/400 #111111
- [ ] "Guests can see who is going" @95,330 198x20 Poppins 13px/400 #6B6B73
- [ ] button @319,312 50x30 Poppins 16px/400 #111111 bg #A5391C r 15px pad 3px transition background 0.15s
- [ ] @342,315 24x24 bg #FFFFFF r 12px shadow rgba(0, 0, 0, 0.2) 0px 1px 3px 0px transition transform 0.15s
- [ ] button @29,358 356x80 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 14px
- [ ] "Tickets" @95,366 242x24 Poppins 16px/400 #111111
- [ ] "Edit prices, ticket types and how many" @95,390 242x39 Poppins 13px/400 #6B6B73
- [ ] button @29,438 356x61 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 14px
- [ ] "Sales" @95,446 242x24 Poppins 16px/400 #111111
- [ ] "Revenue and tickets sold" @95,470 242x20 Poppins 13px/400 #6B6B73
- [ ] button @29,499 356x61 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 14px
- [ ] "Stats" @95,507 242x24 Poppins 16px/400 #111111
- [ ] "Views, saves, shares, conversion" @95,531 242x20 Poppins 13px/400 #6B6B73
- [ ] button @29,559 356x61 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 14px
- [ ] "Check in guests" @95,567 242x24 Poppins 16px/400 #111111
- [ ] "Scan tickets at the door" @95,591 242x20 Poppins 13px/400 #6B6B73
- [ ] button @29,620 356x61 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 14px
- [ ] "Refunds" @95,628 242x24 Poppins 16px/400 #111111
- [ ] "No waiting on you" @95,652 242x20 Poppins 13px/400 #6B6B73
- [ ] button @29,680 356x61 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 14px
- [ ] "Payouts" @95,688 242x24 Poppins 16px/400 #111111
- [ ] "Get your money" @95,712 242x20 Poppins 13px/400 #6B6B73
- [ ] button @29,741 356x60 Poppins 16px/400 #111111 pad 8px 16px gap 14px
- [ ] "Boost this Link" @95,749 242x24 Poppins 16px/400 #111111
- [ ] "$50 · top of Home for 3 days" @95,773 242x20 Poppins 13px/400 #6B6B73
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

Polish later:

- [ ] Each row: icon in a peach rounded tile, title 14px/600, sub 12px grey. Dev rows use bare red outline icons at 17px titles.

### 11.4 Edit ticket tiers [P1]

- Note: No dev screen: Needs a hosted ticketed Link.
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_edittix.png`

Changes (current dev -> target):

- [ ] Tier cards (name, $ price, quantity, X), Refunds policy chips (No refunds / 24 hrs before / 7 days before), "+ Add a ticket type", "Save tickets". Needs a hosted ticketed Link.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Tickets" @175,74 65x28 Poppins 18px/600 #111111
- [ ] "Edit names, prices and how many. Changes show on the Link ri" @28,120 358x59 Poppins 13px/400 #6B6B73 pad 0px 4px
- [ ] @28,189 358x120 bg #FFFFFF r 18px pad 14px gap 8px
- [ ] input @42,203 304x26 Poppins 16px/700 #111111 pad 1px 2px
- [ ] button @354,203 18x25 Poppins 16px/400 #111111
- [ ] "$" @42,237 161x58 Poppins 15px/400 #111111 bg #F4F1EE r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] input @80,253 106x25 Poppins 15px/400 #111111 pad 1px 2px
- [ ] @211,237 161x58 bg #F4F1EE r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] input @258,253 97x25 Poppins 15px/400 #111111 pad 1px 2px
- [ ] @28,319 358x120 bg #FFFFFF r 18px pad 14px gap 8px
- [ ] input @42,333 304x26 Poppins 16px/700 #111111 pad 1px 2px
- [ ] button @354,333 18x25 Poppins 16px/400 #111111
- [ ] "$" @42,367 161x58 Poppins 15px/400 #111111 bg #F4F1EE r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] input @80,383 106x25 Poppins 15px/400 #111111 pad 1px 2px
- [ ] @211,367 161x58 bg #F4F1EE r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] input @258,383 97x25 Poppins 15px/400 #111111 pad 1px 2px
- [ ] @28,449 358x120 bg #FFFFFF r 18px pad 14px gap 8px
- [ ] input @42,463 304x26 Poppins 16px/700 #111111 pad 1px 2px
- [ ] button @354,463 18x25 Poppins 16px/400 #111111
- [ ] "$" @42,497 161x58 Poppins 15px/400 #111111 bg #F4F1EE r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] input @80,513 106x25 Poppins 15px/400 #111111 pad 1px 2px
- [ ] @211,497 161x58 bg #F4F1EE r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] input @258,513 97x25 Poppins 15px/400 #111111 pad 1px 2px
- [ ] @28,579 358x130 bg #FFFFFF r 18px pad 14px
- [ ] "Refunds" @42,593 330x23 Poppins 15px/700 #111111
- [ ] "Buyers see this before they pay." @42,618 330x19 Poppins 12.5px/400 #6B6B73
- [ ] @42,647 330x48 bg #E6E2DE r 24px pad 4px gap 4px
- [ ] button "No refunds" @46,651 105x40 Poppins 14px/600 #111111 bg #FFFFFF r 20px shadow rgba(0, 0, 0, 0.08) 0px 2px 6px 0px
- [ ] button "24 hrs before" @155,651 105x40 Poppins 14px/500 #6B6B73 r 20px
- [ ] button "7 days before" @263,651 105x40 Poppins 14px/500 #6B6B73 r 20px
- [ ] button "Add a ticket type" @28,719 358x50 Poppins 15px/600 #A5391C bg #F6DED3 r 25px pad 0px 22px gap 6px transition transform 0.15s
- [ ] button "Save tickets" @28,779 358x52 Poppins 15px/600 #FFFFFF bg #A5391C r 25px pad 0px 22px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 11.5 Payouts [P1]

- Note: No dev screen: Needs host.
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_payouts.png`

Changes (current dev -> target):

- [ ] "Get set up to sell" with 3 steps (Who you are, Where money goes, Verify it is you), "Set up with Stripe". Needs host.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Payouts" @170,74 74x28 Poppins 18px/600 #111111
- [ ] "Get set up to sell" @32,134 350x29 Poppins 24px/700 #111111
- [ ] "Add your bank once. Money from ticket sales lands there auto" @32,169 350x46 Poppins 15px/400 #6B6B73
- [ ] @28,233 358x183 bg #FFFFFF@0.78 r 20px border 1px #A5391C@0.06 shadow rgba(255, 255, 255, 0.7) 0px 1px 0px 0px inset, rgba(80, 40, 20, 0.06) backdrop blur(16px) saturate(1.3)
- [ ] "Who you are" @95,242 274x24 Poppins 16px/400 #111111
- [ ] "Name and date of birth" @95,266 274x20 Poppins 13px/400 #6B6B73
- [ ] "Where money goes" @95,302 274x24 Poppins 16px/400 #111111
- [ ] "Bank account or debit card" @95,326 274x20 Poppins 13px/400 #6B6B73
- [ ] "Verify it is you" @95,363 274x24 Poppins 16px/400 #111111
- [ ] "Photo of your ID" @95,387 274x20 Poppins 13px/400 #6B6B73
- [ ] button "Set up with Stripe" @28,433 358x50 Poppins 15px/600 #FFFFFF bg #A5391C r 25px pad 0px 22px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] "Takes about 3 minutes. You can post Links before this." @28,483 358x28 Poppins 12px/400 #6B6B73 pad 10px 0px 0px
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 11.6 Set up payouts (Stripe) [P1]

- Note: No dev screen: Needs host.
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_stripeonb.png`

Changes (current dev -> target):

- [ ] "0 of 3 done", 3 steps, disabled "Finish and start selling". Needs host.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Set up payouts" @138,74 137x28 Poppins 18px/600 #111111
- [ ] @32,130 350x6 bg #ECEDF1 r 3px
- [ ] "0 of 3 done. Stripe holds this, JoinLinks never sees your ba" @32,136 350x46 Poppins 12.5px/400 #6B6B73 pad 8px 0px 0px
- [ ] @28,196 358x183 bg #FFFFFF@0.78 r 20px border 1px #A5391C@0.06 shadow rgba(255, 255, 255, 0.7) 0px 1px 0px 0px inset, rgba(80, 40, 20, 0.06) backdrop blur(16px) saturate(1.3)
- [ ] button @29,197 356x61 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 14px
- [ ] "Who you are" @95,205 242x24 Poppins 16px/500 #111111
- [ ] "Legal name and date of birth" @95,229 242x20 Poppins 13px/400 #6B6B73
- [ ] button @29,258 356x61 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 14px
- [ ] "Where money goes" @95,266 242x24 Poppins 16px/500 #111111
- [ ] "Bank account or debit card" @95,290 242x20 Poppins 13px/400 #6B6B73
- [ ] button @29,318 356x60 Poppins 16px/400 #111111 pad 8px 16px gap 14px
- [ ] "Verify it is you" @95,326 242x24 Poppins 16px/500 #111111
- [ ] "Photo of your ID" @95,350 242x20 Poppins 13px/400 #6B6B73
- [ ] "Finish and start selling" @28,397 358x50 Poppins 15px/600 #111111 bg #ECEDF1 r 25px pad 0px 22px gap 6px transition transform 0.15s
- [ ] "Money lands 2 business days after each Link ends." @12,447 390x42 Poppins 12px/400 #6B6B73 pad 12px 30px
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 11.7 Drafts [P2]

- Note: No dev screen: It waits here until you post it." Dev drafts entry is not exposed outside Create.
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_drafts.png`

Changes (current dev -> target):

- [ ] Empty state "No drafts yet - Start a Link and tap Save as draft. It waits here until you post it." Dev drafts entry is not exposed outside Create.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Drafts" @179,74 55x28 Poppins 18px/600 #111111
- [ ] "Start a Link and tap Save as draft. It waits here until you " @12,116 390x227 Poppins 14px/400 #6B6B73 pad 60px 30px 40px
- [ ] "No drafts yet" @154,238 105x23 Poppins 16px/700 #111111
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 11.8 Sales and stats [P2]

- Note: No dev screen: Needs host.
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_sales.png`

Changes (current dev -> target):

- [ ] $0.00, tiers with sold counts, This week Views/Saves/Shares, "Boost this Link". Needs host.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Sales and stats" @106,74 140x28 Poppins 18px/600 #111111
- [ ] button "Edit tickets" @286,70 104x36 Poppins 13px/600 #A5391C bg #F6DED3 r 18px pad 0px 16px gap 6px transition transform 0.15s
- [ ] "$0.00" @28,124 358x45 Poppins 30px/700 #111111
- [ ] "0 tickets · Rooftop Day Party" @28,169 358x20 Poppins 13px/400 #6B6B73
- [ ] @28,203 358x183 bg #FFFFFF@0.78 r 20px border 1px #A5391C@0.06 shadow rgba(255, 255, 255, 0.7) 0px 1px 0px 0px inset, rgba(80, 40, 20, 0.06) backdrop blur(16px) saturate(1.3)
- [ ] "Early Bird" @45,212 267x24 Poppins 16px/400 #111111
- [ ] "$20 each" @45,236 267x20 Poppins 13px/400 #6B6B73
- [ ] "0 · $0" @326,221 43x24 Poppins 16px/700 #111111
- [ ] "General Admission" @45,272 267x24 Poppins 16px/400 #111111
- [ ] "$30 each" @45,296 267x20 Poppins 13px/400 #6B6B73
- [ ] "0 · $0" @326,282 43x24 Poppins 16px/700 #111111
- [ ] "VIP · open bar first hour" @45,333 267x24 Poppins 16px/400 #111111
- [ ] "$65 each" @45,357 267x20 Poppins 13px/400 #6B6B73
- [ ] "0 · $0" @326,342 43x24 Poppins 16px/700 #111111
- [ ] "This week" @12,385 390x43 Poppins 16.5px/700 #111111 ls 1.3px pad 18px 16px 0px
- [ ] @28,428 114x76 bg #FFFFFF r 16px pad 14px
- [ ] "426" @66,443 38x28 Poppins 20px/700 #111111
- [ ] "Views" @42,472 86x18 Poppins 12px/400 #6B6B73
- [ ] @150,428 114x76 bg #FFFFFF r 16px pad 14px
- [ ] "60" @194,443 26x28 Poppins 20px/700 #111111
- [ ] "Saves" @164,472 86x18 Poppins 12px/400 #6B6B73
- [ ] @272,428 114x76 bg #FFFFFF r 16px pad 14px
- [ ] "18" @319,443 20x28 Poppins 20px/700 #111111
- [ ] "Shares" @286,472 86x18 Poppins 12px/400 #6B6B73
- [ ] button "Boost this Link" @28,522 358x50 Poppins 15px/600 #A5391C bg #F6DED3 r 25px pad 0px 22px gap 6px transition transform 0.15s
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

## Part 12: Communities

### 12.1 Community page [P1]

- Note: Dev frame was mid-load (spinner).
- Dev build: `ba/dev_community.png`
- Figma: Not capturednot in Figma
- Final design: `ba/final_community.png`

Changes (current dev -> target):

- [ ] Final hero is the community's cover photo, full-width about 35%. Dev shows a flat peach block with a letter "H" when there is no cover. Require a cover, or use a photo fallback.
- [ ] Meta line: final reads "Greater LA · 1.2k members · Outdoors". Dev shows only "88 members".
- [ ] Primary CTA: final reads "Join" (non-member). Dev reads "Join the chat" for a member. Check the state logic.
- [ ] Final has an "About" card (origin story) and rows (Where, Members...). Dev has tabs Upcoming / Posts / Chats / Photos with a spinner.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] image @12,12 390x210 r 0px fit cover
- [ ] button @24,66 44x44 Poppins 16px/400 #111111 bg #FFFFFF@0.6 r 22px border 1px #FFFFFF@0.75 shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] button @346,66 44x44 Poppins 16px/400 #111111 bg #FFFFFF@0.6 r 22px border 1px #FFFFFF@0.75 shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] image @28,180 84x84 r 42px fit cover
- [ ] "Young Adults Bible Study" @28,270 358x29 Poppins 24px/700 #111111
- [ ] "Inglewood · · Faith" @28,305 358x21 Poppins 14px/400 #6B6B73
- [ ] button "324 members" @111,305 99x21 Poppins 14px/700 #A5391C
- [ ] "Wednesday nights, come as you are." @28,332 358x21 Poppins 14px/400 #111111
- [ ] button "Join" @28,365 358x50 Poppins 15px/600 #FFFFFF bg #A5391C r 25px pad 0px 22px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] "About" @32,437 350x28 Poppins 18px/700 #111111
- [ ] @28,474 358x267 bg #FFFFFF r 22px pad 18px gap 16px shadow rgba(0, 0, 0, 0.05) 0px 2px 12px 0px
- [ ] "Where" @78,504 198x23 Poppins 15px/400 #111111
- [ ] "Inglewood" @288,504 80x23 Poppins 15px/600 #111111
- [ ] "Meets" @78,552 216x23 Poppins 15px/400 #111111
- [ ] "Monthly" @306,552 62x23 Poppins 15px/600 #111111
- [ ] "Members" @78,600 250x23 Poppins 15px/400 #111111
- [ ] "324" @340,600 28x23 Poppins 15px/600 #111111
- [ ] "Faith" @46,651 61x32 Poppins 13px/600 #A5391C bg #FBEDE6 r 16px pad 0px 14px
- [ ] "Bible study" @115,651 101x32 Poppins 13px/600 #A5391C bg #FBEDE6 r 16px pad 0px 14px
- [ ] "Worship" @224,651 83x32 Poppins 13px/600 #A5391C bg #FBEDE6 r 16px pad 0px 14px
- [ ] "Community service" @46,691 158x32 Poppins 13px/600 #A5391C bg #FBEDE6 r 16px pad 0px 14px
- [ ] @28,755 358x73 bg #F4F1EE r 20px pad 16px 18px gap 12px
- [ ] "Upcoming Links, posts, chats and photos open up once you are" @78,771 290x41 Poppins 13.5px/400 #6B6B73
- [ ] @28,760 358x70 bg #FFFFFF@0.6 r 35px border 1px #FFFFFF@0.75 pad 0px 10px shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] button @41,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] button @112,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] button @183,771 48x48 Poppins 16px/400 #111111
- [ ] @183,776 48x38 bg #A5391C r 19px shadow rgba(165, 57, 28, 0.4) 0px 4px 12px 0px
- [ ] button @234,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] button @305,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] image @324,779 30x30 r 15px fit cover
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

Polish later:

- [ ] Logo avatar overlaps the hero bottom-left with a white 3px ring in both. Final avatar is a photo.
- [ ] Title 22px/800 in final.

### 12.2 Join requests [P1]

- Note: No dev screen: Needs admin.
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_reqs.png`

Changes (current dev -> target):

- [ ] Request cards with answer quote + X / check buttons, "Approve all 3". Needs admin.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Join requests" @145,74 123x28 Poppins 18px/600 #111111
- [ ] "Inglewood Bible Study · 3 waiting" @12,116 390x34 Poppins 13px/400 #6B6B73 pad 2px 20px 12px
- [ ] @28,150 358x342 bg #FFFFFF@0.78 r 20px border 1px #A5391C@0.06 shadow rgba(255, 255, 255, 0.7) 0px 1px 0px 0px inset, rgba(80, 40, 20, 0.06) backdrop blur(16px) saturate(1.3)
- [ ] button @43,165 44x44 Poppins 16px/400 #111111
- [ ] image @43,165 44x44 r 50% fit cover
- [ ] "Simi" @99,165 176x23 Poppins 15px/700 #111111
- [ ] "What brings you here?" @99,189 176x18 Poppins 12px/400 #6B6B73
- [ ] "“Looking for a Bible study close to home”" @99,210 176x39 Poppins 14px/400 #111111
- [ ] button @287,188 38x38 Poppins 16px/400 #111111 bg #ECEDF1 r 19px
- [ ] button @333,188 38x38 Poppins 16px/400 #111111 bg #A5391C r 19px
- [ ] button @43,278 44x44 Poppins 16px/400 #111111
- [ ] image @43,278 44x44 r 50% fit cover
- [ ] "Lyssa Janel" @99,278 176x23 Poppins 15px/700 #111111
- [ ] "What brings you here?" @99,302 176x18 Poppins 12px/400 #6B6B73
- [ ] "“A friend told me about it”" @99,324 176x39 Poppins 14px/400 #111111
- [ ] button @287,302 38x38 Poppins 16px/400 #111111 bg #ECEDF1 r 19px
- [ ] button @333,302 38x38 Poppins 16px/400 #111111 bg #A5391C r 19px
- [ ] button @43,392 44x44 Poppins 16px/400 #111111
- [ ] image @43,392 44x44 r 50% fit cover
- [ ] "JenniferL" @99,392 176x23 Poppins 15px/700 #111111
- [ ] "What brings you here?" @99,416 176x18 Poppins 12px/400 #6B6B73
- [ ] "“I want to grow in my faith with other people”" @99,437 176x39 Poppins 14px/400 #111111
- [ ] button @287,415 38x38 Poppins 16px/400 #111111 bg #ECEDF1 r 19px
- [ ] button @333,415 38x38 Poppins 16px/400 #111111 bg #A5391C r 19px
- [ ] button "Approve all 3" @123,514 168x50 Poppins 15px/600 #FFFFFF bg #A5391C r 25px pad 0px 34px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 12.3 Edit community [P2]

- Note: No dev screen: Dev requires community admin; the test account is only a Member.
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_cedit.png`

Changes (current dev -> target):

- [ ] Cover, logo, Name, Area, Description, What it's about chips, Save pill in the header. Dev requires community admin; the test account is only a Member.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Edit community" @123,74 145x28 Poppins 18px/600 #111111
- [ ] button "Save" @325,70 65x36 Poppins 13px/600 #FFFFFF bg #A5391C r 18px pad 0px 16px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] @12,116 390x871 bg #F0ECE9 pad 10px 16px 60px gap 10px
- [ ] button @28,126 358x160 Poppins 16px/400 #111111 r 22px
- [ ] image @28,126 358x160 r 0px fit cover
- [ ] button "Change cover" @276,304 110x20 Poppins 13px/600 #A5391C gap 4px
- [ ] button @42,288 84x84 Poppins 16px/400 #111111 r 42px border 4px #F4F1EE
- [ ] image @46,292 76x76 r 0px fit cover
- [ ] "Change logo" @138,344 84x28 Poppins 13px/400 #6B6B73 pad 0px 0px 8px
- [ ] "NAME" @28,382 358x34 Poppins 13px/600 #6B6B73 ls 1.3px pad 14px 4px 0px
- [ ] @28,425 358x58 bg #FFFFFF r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] input @45,442 324x25 Poppins 15px/400 #111111 pad 1px 2px
- [ ] "AREA" @28,493 358x34 Poppins 13px/600 #6B6B73 ls 1.3px pad 14px 4px 0px
- [ ] @28,537 358x58 bg #FFFFFF r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] input @79,553 290x25 Poppins 15px/400 #111111 pad 1px 2px
- [ ] "DESCRIPTION" @28,605 358x34 Poppins 13px/600 #6B6B73 ls 1.3px pad 14px 4px 0px
- [ ] @28,648 358x92 bg #FFFFFF r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] textarea "Tuesday night Bible study in Inglewood. Come as you are." @45,649 324x90 Poppins 15px/400 #111111 pad 14px 0px
- [ ] "WHAT IT'S ABOUT" @28,750 358x34 Poppins 13px/600 #6B6B73 ls 1.3px pad 14px 4px 0px
- [ ] button "Outdoors" @28,794 95x39 Poppins 14px/500 #111111 bg #ECEDF1 r 24px pad 9px 15px
- [ ] button "Game Night" @131,794 115x39 Poppins 14px/500 #111111 bg #ECEDF1 r 24px pad 9px 15px
- [ ] button "Faith" @254,794 65x39 Poppins 14px/500 #FFFFFF bg #A5391C r 24px pad 9px 15px
- [ ] button "Fitness" @28,841 79x39 Poppins 14px/500 #111111 bg #ECEDF1 r 24px pad 9px 15px
- [ ] button "Nightlife" @115,841 88x39 Poppins 14px/500 #111111 bg #ECEDF1 r 24px pad 9px 15px
- [ ] button "Networking" @211,841 110x39 Poppins 14px/500 #111111 bg #ECEDF1 r 24px pad 9px 15px
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 12.4 Communities tab (organizer/member) [P2]

- Note: No dev screen: Dev has no standalone Communities tab; the closest is Discover > Communities.
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_comms.png`

Changes (current dev -> target):

- [ ] Organizer / Member switch, joined community rows, then a big swipe card (OUTDOORS tag, name, chips "Greater LA / 1.2k members / Outdoors", blurb, "Join" + "Take a look"). Dev has no standalone Communities tab; the closest is Discover > Communities.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @26,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Communities" @148,75 117x26 Poppins 17px/800 #111111 ls -0.2px
- [ ] button @346,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] button "Organizer" @127,128 74x23 Poppins 15px/500 #A8A29E
- [ ] button "Member" @222,128 65x23 Poppins 15px/700 #111111
- [ ] button @28,163 311x68 Poppins 16px/400 #111111 bg #FFFFFF r 20px pad 8px gap 12px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] image @36,171 52x52 r 12px fit cover
- [ ] "The Good Company Collective" @100,174 231x23 Poppins 15px/600 #111111
- [ ] "Member" @100,200 231x20 Poppins 13px/400 #6B6B73
- [ ] button @349,163 250x68 Poppins 16px/400 #111111 bg #FFFFFF r 20px pad 8px gap 12px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] image @357,171 52x52 r 12px fit cover
- [ ] @28,251 358x491 bg #FFFFFF r 28px shadow rgba(0, 0, 0, 0.1) 0px 10px 30px 0px, rgba(255, 255, 255, 0.6) 0px 1px
- [ ] image @28,251 358x250 r 0px fit cover
- [ ] "OUTDOORS" @42,265 91x28 Poppins 10.5px/800 #FFFFFF ls 0.9px bg #121214@0.4 r 12px border 1px #FFFFFF@0.22 pad 5px 11px backdrop blur(20px) saturate(1.6)
- [ ] image @44,515 46x46 r 23px fit cover
- [ ] "Young, bLAck, & Outside" @101,527 237x23 Poppins 19px/700 #111111
- [ ] "Greater LA" @44,573 94x25 Poppins 11.5px/600 #6B6258 bg #F1ECE7 r 9px pad 4px 9px
- [ ] "1.2k members" @144,573 98x25 Poppins 11.5px/600 #6B6258 bg #F1ECE7 r 9px pad 4px 9px
- [ ] "Outdoors" @248,573 72x25 Poppins 11.5px/600 #6B6258 bg #F1ECE7 r 9px pad 4px 9px
- [ ] "Helping Black adults across LA make genuine friendships thro" @44,611 326x63 Poppins 14px/400 #59524B
- [ ] button "Join" @44,690 158x36 Poppins 13px/600 #FFFFFF bg #A5391C r 18px pad 0px 16px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] button "Take a look" @212,690 158x36 Poppins 13px/600 #A5391C bg #F6DED3 r 18px pad 0px 16px gap 6px transition transform 0.15s
- [ ] @28,758 358x491 bg #FFFFFF r 28px shadow rgba(0, 0, 0, 0.1) 0px 10px 30px 0px, rgba(255, 255, 255, 0.6) 0px 1px
- [ ] image @28,758 358x250 r 0px fit cover
- [ ] "NETWORKING" @42,772 105x28 Poppins 10.5px/800 #FFFFFF ls 0.9px bg #121214@0.4 r 12px border 1px #FFFFFF@0.22 pad 5px 11px backdrop blur(20px) saturate(1.6)
- [ ] @28,760 358x70 bg #FFFFFF@0.6 r 35px border 1px #FFFFFF@0.75 pad 0px 10px shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] button @41,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] button @112,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] button @183,771 48x48 Poppins 16px/400 #111111
- [ ] @183,776 48x38 bg #A5391C r 19px shadow rgba(165, 57, 28, 0.4) 0px 4px 12px 0px
- [ ] button @234,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] button @305,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] image @324,779 30x30 r 15px fit cover
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 12.5 Community settings [P2]

- Note: No dev screen: Needs admin.
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_csettings.png`

Changes (current dev -> target):

- [ ] PEOPLE: Join requests (3 waiting, red badge), Members and co-leaders, Joining rules; MONEY AND CHAT: Money (Free to join), Chat rules; Delete community. Needs admin.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Community settings" @113,74 188x28 Poppins 18px/600 #111111
- [ ] image @32,126 56x56 r 28px fit cover
- [ ] "Inglewood Bible Study" @100,130 282x26 Poppins 17px/700 #111111
- [ ] "8 members · You lead this" @100,159 282x20 Poppins 13px/400 #6B6B73
- [ ] "PEOPLE" @32,202 350x34 Poppins 13px/600 #6B6B73 ls 1.3px pad 14px 4px 0px
- [ ] @28,244 358x202 bg #FFFFFF@0.78 r 20px border 1px #A5391C@0.06 shadow rgba(255, 255, 255, 0.7) 0px 1px 0px 0px inset, rgba(80, 40, 20, 0.06) backdrop blur(16px) saturate(1.3)
- [ ] button @29,245 356x61 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 14px
- [ ] "Join requests" @95,253 202x24 Poppins 16px/400 #111111
- [ ] "3 waiting" @95,277 202x20 Poppins 13px/400 #6B6B73
- [ ] "3" @311,263 22x22 Poppins 12px/700 #FFFFFF bg #E0344B r 11px pad 0px 6px
- [ ] button @29,305 356x61 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 14px
- [ ] "Members and co-leaders" @95,313 242x24 Poppins 16px/400 #111111
- [ ] "8 members" @95,337 242x20 Poppins 13px/400 #6B6B73
- [ ] button @29,366 356x79 Poppins 16px/400 #111111 pad 8px 16px gap 14px
- [ ] "Joining" @95,374 242x24 Poppins 16px/400 #111111
- [ ] "You approve requests · 1 question · Weekly" @95,398 242x39 Poppins 13px/400 #6B6B73
- [ ] "MONEY AND CHAT" @32,464 350x34 Poppins 13px/600 #6B6B73 ls 1.3px pad 14px 4px 0px
- [ ] @28,505 358x142 bg #FFFFFF@0.78 r 20px border 1px #A5391C@0.06 shadow rgba(255, 255, 255, 0.7) 0px 1px 0px 0px inset, rgba(80, 40, 20, 0.06) backdrop blur(16px) saturate(1.3)
- [ ] button @29,506 356x61 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 14px
- [ ] "Money" @95,514 242x24 Poppins 16px/400 #111111
- [ ] "Free to join" @95,538 242x20 Poppins 13px/400 #6B6B73
- [ ] button @29,567 356x79 Poppins 16px/400 #111111 pad 8px 16px gap 14px
- [ ] "Chat rules" @95,575 242x24 Poppins 16px/400 #111111
- [ ] "You approve promo, spam is blocked" @95,599 242x39 Poppins 13px/400 #6B6B73
- [ ] button "Delete community" @136,676 141x23 Poppins 15px/600 #C0392B
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 12.6 Community members [P2]

- Note: No dev screen: Needs admin in dev.
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_members.png`

Changes (current dev -> target):

- [ ] Search members, rows with verified badge + role pill (Organizer / Member v / Admin v). Needs admin in dev.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Inglewood Bible Study" @106,74 202x28 Poppins 18px/600 #111111
- [ ] @28,120 358x46 bg #FFFFFF r 23px pad 0px 16px gap 10px shadow rgba(80, 40, 20, 0.06) 0px 4px 14px 0px
- [ ] input @72,131 298x25 Poppins 15px/400 #111111 pad 1px 2px
- [ ] @28,176 358x555 bg #FFFFFF@0.78 r 20px border 1px #A5391C@0.06 shadow rgba(255, 255, 255, 0.7) 0px 1px 0px 0px inset, rgba(80, 40, 20, 0.06) backdrop blur(16px) saturate(1.3)
- [ ] button @29,177 356x62 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 12px
- [ ] image @45,185 44x44 r 50% fit cover
- [ ] "Dee" @101,185 93x24 Poppins 16px/700 #111111
- [ ] "@in2pink" @101,210 191x20 Poppins 13px/400 #6B6B73
- [ ] "Organizer" @304,198 65x20 Poppins 13px/600 #A5391C gap 4px
- [ ] button @29,239 356x62 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 12px
- [ ] image @45,247 44x44 r 50% fit cover
- [ ] "Erin Wilson" @101,247 80x24 Poppins 16px/700 #111111
- [ ] "@erinwilson" @101,272 165x20 Poppins 13px/400 #6B6B73
- [ ] "Member" @278,253 91x32 Poppins 13px/600 #8A7F78 bg #F4F1EE r 14px pad 6px 10px gap 4px
- [ ] button @29,300 356x62 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 12px
- [ ] image @45,308 44x44 r 50% fit cover
- [ ] "Carla MEd" @101,308 80x24 Poppins 16px/700 #111111
- [ ] "@carlamed" @101,333 165x20 Poppins 13px/400 #6B6B73
- [ ] "Member" @278,315 91x32 Poppins 13px/600 #8A7F78 bg #F4F1EE r 14px pad 6px 10px gap 4px
- [ ] button @29,362 356x62 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 12px
- [ ] image @45,370 44x44 r 50% fit cover
- [ ] "JenniferL" @101,370 80x24 Poppins 16px/700 #111111
- [ ] "@jenniferl" @101,395 165x20 Poppins 13px/400 #6B6B73
- [ ] "Member" @278,376 91x32 Poppins 13px/600 #8A7F78 bg #F4F1EE r 14px pad 6px 10px gap 4px
- [ ] button @29,423 356x62 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 12px
- [ ] image @45,431 44x44 r 50% fit cover
- [ ] "Simi" @101,431 165x24 Poppins 16px/700 #111111
- [ ] "@simi" @101,456 165x20 Poppins 13px/400 #6B6B73
- [ ] "Member" @278,438 91x32 Poppins 13px/600 #8A7F78 bg #F4F1EE r 14px pad 6px 10px gap 4px
- [ ] button @29,485 356x62 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 12px
- [ ] image @45,493 44x44 r 50% fit cover
- [ ] "Ryzshaud" @101,493 165x24 Poppins 16px/700 #111111
- [ ] "@ryzshaud" @101,518 165x20 Poppins 13px/400 #6B6B73
- [ ] "Member" @278,499 91x32 Poppins 13px/600 #8A7F78 bg #F4F1EE r 14px pad 6px 10px gap 4px
- [ ] button @29,546 356x62 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 12px
- [ ] image @45,554 44x44 r 50% fit cover
- [ ] "Lyssa Janel" @101,554 165x24 Poppins 16px/700 #111111
- [ ] "@lyssajanel" @101,579 165x20 Poppins 13px/400 #6B6B73
- [ ] "Member" @278,561 91x32 Poppins 13px/600 #8A7F78 bg #F4F1EE r 14px pad 6px 10px gap 4px
- [ ] button @29,608 356x62 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 12px
- [ ] image @45,616 44x44 r 50% fit cover
- [ ] "Jelani King" @101,616 86x24 Poppins 16px/700 #111111
- [ ] "@jelaniking" @101,641 176x20 Poppins 13px/400 #6B6B73
- [ ] "Admin" @289,622 80x32 Poppins 13px/600 #A5391C bg #F4F1EE r 14px pad 6px 10px gap 4px
- [ ] button @29,669 356x61 Poppins 16px/400 #111111 pad 8px 16px gap 12px
- [ ] image @45,677 44x44 r 50% fit cover
- [ ] "WeLoveKaraoke" @101,677 80x24 Poppins 16px/700 #111111
- [ ] "@welovekaraoke" @101,702 165x20 Poppins 13px/400 #6B6B73
- [ ] "Member" @278,684 91x32 Poppins 13px/600 #8A7F78 bg #F4F1EE r 14px pad 6px 10px gap 4px
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 12.7 Community setup checklist [P2]

- Note: No dev screen: Not reached in dev (would create a community).
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_setup.png`

Changes (current dev -> target):

- [ ] "Inglewood Bible Study is live", progress 5 of 5, steps (Add co-leaders, Who can join, How often you meet, Welcome post, Share it), "Go to your community". Not reached in dev (would create a community).

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] image @12,12 390x230 r 0px fit cover
- [ ] button @24,66 44x44 Poppins 16px/400 #111111 bg #FFFFFF@0.6 r 22px border 1px #FFFFFF@0.75 shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] @12,214 390x662 bg #F0ECE9 r 28px 28px 0px 0px pad 22px 20px 30px gap 10px
- [ ] image @32,174 84x84 r 42px fit cover
- [ ] "Inglewood Bible Study is live 🎉" @32,268 350x60 Poppins 25px/700 #111111
- [ ] "A few quick steps to get people in the door. Skip anything, " @32,338 350x46 Poppins 15px/400 #6B6B73
- [ ] @32,406 304x8 bg #ECEDF1 r 4px
- [ ] @32,406 304x8 bg #A5391C r 4px transition width 0.3s
- [ ] "5 of 5" @346,400 36x20 Poppins 13px/600 #6B6B73
- [ ] @32,436 350x343 bg #FFFFFF@0.78 r 20px border 1px #A5391C@0.06 shadow rgba(255, 255, 255, 0.7) 0px 1px 0px 0px inset, rgba(80, 40, 20, 0.06) backdrop blur(16px) saturate(1.3)
- [ ] button @33,437 348x80 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 14px
- [ ] @49,456 40x40 bg #1B7F4B r 20px
- [ ] "Add co-leaders" @103,445 230x24 Poppins 16px/600 #6B6B73
- [ ] "People who help post Links and approve members" @103,469 230x39 Poppins 13px/400 #6B6B73
- [ ] button @33,517 348x61 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 14px
- [ ] @49,526 40x40 bg #1B7F4B r 20px
- [ ] "Who can join" @103,525 230x24 Poppins 16px/600 #6B6B73
- [ ] "You approve requests · 1 question" @103,549 230x20 Poppins 13px/400 #6B6B73
- [ ] button @33,577 348x61 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 14px
- [ ] @49,587 40x40 bg #1B7F4B r 20px
- [ ] "How often you meet" @103,585 230x24 Poppins 16px/600 #6B6B73
- [ ] "Weekly" @103,609 230x20 Poppins 13px/400 #6B6B73
- [ ] button @33,638 348x61 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 14px
- [ ] @49,647 40x40 bg #1B7F4B r 20px
- [ ] "Welcome post" @103,646 230x24 Poppins 16px/600 #6B6B73
- [ ] "Announce it on the main feed" @103,670 230x20 Poppins 13px/400 #6B6B73
- [ ] button @33,698 348x79 Poppins 16px/400 #111111 pad 8px 16px gap 14px
- [ ] @49,718 40x40 bg #1B7F4B r 20px
- [ ] "Share it" @103,706 230x24 Poppins 16px/600 #6B6B73
- [ ] "Send to friends or post to your Instagram Story" @103,730 230x39 Poppins 13px/400 #6B6B73
- [ ] button "Go to your community" @32,796 350x50 Poppins 15px/600 #FFFFFF bg #A5391C r 25px pad 0px 22px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

## Part 13: Venues

### 13.1 List a venue [P1]

- Dev build: `ba/dev_venue.png`
- Figma: `ba/figma_venue.png`
- Final design: `ba/final_venue.png`

Changes (current dev -> target):

- [ ] Final skips "What are you listing?". Venue mode goes straight to the venue form: hero photo, "+ Add photos", then an import card "Already on Peerspace or Giggster? Paste it and JL AI fills in your photos, details and pricing." with a https:// field, "Fill it in for me", and "No link? Fill it in manually".
- [ ] Dev shows a 3-option chooser (Venue / Service / Class). Final lists venues only from this mode. Drop Service/Class from create for beta, or move them behind Venue.
- [ ] Add back (<) and close (X) at the top. The mode pill sits at the bottom, same as Create Link.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] @12,12 390x734 bg #F0ECE9
- [ ] @12,12 390x104 bg #F4F1EE pad 54px 12px 6px
- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] button @348,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] button @28,122 358x190 Poppins 16px/400 #111111 r 22px
- [ ] image @28,122 358x190 r 0px fit cover
- [ ] button "Add photos" @28,330 358x20 Poppins 13px/600 #A5391C gap 4px
- [ ] @28,360 358x228 bg #FFFFFF r 18px pad 14px 16px gap 8px
- [ ] "Already on Peerspace or Giggster?" @44,374 326x21 Poppins 14px/700 #111111
- [ ] "Paste it and JL AI fills in your photos, details and pricing" @44,399 326x38 Poppins 12.5px/400 #6B6B73
- [ ] @44,445 326x58 bg #F4F1EE r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] input @93,461 260x25 Poppins 15px/400 #111111 pad 1px 2px
- [ ] button "Fill it in for me" @44,511 326x36 Poppins 13px/600 #A5391C bg #F6DED3 r 18px pad 0px 16px gap 6px transition transform 0.15s
- [ ] button "No link? Fill it in manually" @130,555 154x19 Poppins 12.5px/400 #8A7F78
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s
- [ ] "Make a Link, start a community, or list your venue" @89,717 236x56 Poppins 13px/500 #5E554F ls -0.1px bg #FFFFFF r 14px pad 10px 16px shadow rgba(60, 30, 15, 0.08) 0px 1px 2px 0px, rgba(60, 30, 15, 0.18) 0px 8px anim mcIn, mcBob 0.38s, 3.2s cubic-bezier(0.2, 0.9, 0.3, 1.15), ease-in-out
- [ ] @83,787 249x41 bg #181310@0.92 r 22px pad 4px gap 2px shadow rgba(255, 255, 255, 0.08) 0px 0px 0px 0.5px inset, rgba(0, 0, 0, 0.24) backdrop blur(12px)
- [ ] button "LINK" @87,791 57x33 Poppins 11.5px/650 #FFFFFF@0.62 ls 0.9px r 18px pad 8px 14px transition background, color 0.2s, 0.2s
- [ ] button "COMMUNITY" @146,791 110x33 Poppins 11.5px/650 #FFFFFF@0.62 ls 0.9px r 18px pad 8px 14px transition background, color 0.2s, 0.2s
- [ ] button "VENUE" @257,791 70x33 Poppins 11.5px/800 #111111 ls 0.9px bg #FFFFFF r 18px pad 8px 14px shadow rgba(0, 0, 0, 0.25) 0px 1px 3px 0px transition background, color 0.2s, 0.2s

Polish later:

- [ ] "Fill it in for me" button is peach #F6DED3 with orange text and a sparkle icon.

### 13.2 Venue page [P1]

- Dev build: Not capturednot in dev build
- Figma: `ba/figma_venue_page.png`
- Final design: `ba/final_venue_page.png`

Changes (current dev -> target):

- [ ] Final venue page: photo hero with "View all 5 photos", VENUE eyebrow, name, area chip + "New listing", three stat tiles (CAPACITY 150 / AVAILABILITY Every day / MIN. HOURS 2 hr min), About the space, Great for chips, and a sticky full-width "Submit an Offer" button.
- [ ] Not captured in the dev build this pass (dev venue cards were placeholder QA rooms). Older Figma had no booking path. Make sure the offer CTA exists.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] image @12,12 390x340 r 0px fit cover
- [ ] button @24,66 44x44 Poppins 16px/400 #111111 bg #FFFFFF@0.6 r 22px border 1px #FFFFFF@0.75 shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] button @294,66 44x44 Poppins 16px/400 #111111 bg #FFFFFF@0.6 r 22px border 1px #FFFFFF@0.75 shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] button @346,66 44x44 Poppins 16px/400 #111111 bg #FFFFFF@0.6 r 22px border 1px #FFFFFF@0.75 shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] button "View all 5 photos" @26,273 162x38 Poppins 13px/700 #111111 bg #FFFFFF@0.6 r 16px border 1px #FFFFFF@0.75 pad 8px 13px gap 6px shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] @12,324 390x1027 bg #F0ECE9 r 28px 28px 0px 0px pad 22px 20px 0px gap 14px
- [ ] "VENUE" @32,346 350x17 Poppins 11px/800 #6B6B73 ls 1.2px
- [ ] "Loft in Leimert Park" @32,369 350x30 Poppins 25px/700 #111111
- [ ] "Leimert Park" @32,409 100x30 Poppins 12px/600 #111111 bg #ECEDF1 r 14px pad 6px 12px
- [ ] "2,400 sq ft" @142,414 66x20 Poppins 13px/400 #6B6B73
- [ ] "★ 5.0 · 32 reviews" @218,414 113x20 Poppins 13px/400 #6B6B73
- [ ] @32,452 111x84 bg #FFFFFF r 16px pad 12px gap 4px
- [ ] "Capacity" @58,488 59x16 Poppins 10.5px/700 #6B6B73 ls 0.6px uppercase
- [ ] "120" @77,508 22x17 Poppins 13.5px/700 #111111
- [ ] @151,452 111x84 bg #FFFFFF r 16px pad 12px gap 4px
- [ ] "Availability" @168,488 78x16 Poppins 10.5px/700 #6B6B73 ls 0.6px uppercase
- [ ] "Every day" @173,508 68x17 Poppins 13.5px/700 #111111
- [ ] @271,452 111x84 bg #FFFFFF r 16px pad 12px gap 4px
- [ ] "Min. hours" @292,488 68x16 Poppins 10.5px/700 #6B6B73 ls 0.6px uppercase
- [ ] "3 hr min" @298,508 56x17 Poppins 13.5px/700 #111111
- [ ] "ABOUT THE SPACE" @32,550 350x34 Poppins 13px/600 #6B6B73 ls 1.3px pad 14px 4px 0px 0px
- [ ] "Leimert Park loft with a sound system and a projector. Creat" @32,598 350x47 Poppins 15px/400 #333333
- [ ] "GREAT FOR" @32,658 350x34 Poppins 13px/600 #6B6B73 ls 1.3px pad 14px 4px 0px 0px
- [ ] "Birthday celebration" @32,706 170x37 Poppins 14px/400 #111111 bg #ECEDF1 r 18px pad 8px 14px
- [ ] "Drinks & mixer" @210,706 126x37 Poppins 14px/400 #111111 bg #ECEDF1 r 18px pad 8px 14px
- [ ] "Community meetup" @32,751 170x37 Poppins 14px/400 #111111 bg #ECEDF1 r 18px pad 8px 14px
- [ ] "Networking event" @210,751 149x37 Poppins 14px/400 #111111 bg #ECEDF1 r 18px pad 8px 14px
- [ ] "Live performance" @32,796 150x37 Poppins 14px/400 #111111 bg #ECEDF1 r 18px pad 8px 14px
- [ ] "WHAT'S INCLUDED" @32,847 350x34 Poppins 13px/600 #6B6B73 ls 1.3px pad 14px 4px 0px 0px
- [ ] button "Submit an Offer · $85 / hour" @28,628 358x54 Poppins 16px/600 #FFFFFF bg #A5391C r 27px pad 0px 22px gap 6px shadow rgba(0, 0, 0, 0.22) 0px 8px 24px 0px transition transform 0.15s
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

Polish later:

- [ ] Stat tiles: white, radius about 16px, orange icon, 10px uppercase label, 15px/700 value.

### 13.3 Booking sent / booked confirmation [P1]

- Note: No dev screen: Not reachable in dev without submitting an offer (a real action).
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_offer_sheet.png`

Changes (current dev -> target):

- [ ] Needs a real booking id; the final renders the same "Your space is listed" layout without one. Not reachable in dev without submitting an offer (a real action).

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] image @12,12 390x340 r 0px fit cover
- [ ] button @24,66 44x44 Poppins 16px/400 #111111 bg #FFFFFF@0.6 r 22px border 1px #FFFFFF@0.75 shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] button @294,66 44x44 Poppins 16px/400 #111111 bg #FFFFFF@0.6 r 22px border 1px #FFFFFF@0.75 shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] button @346,66 44x44 Poppins 16px/400 #111111 bg #FFFFFF@0.6 r 22px border 1px #FFFFFF@0.75 shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] button "View all 5 photos" @26,273 162x38 Poppins 13px/700 #111111 bg #FFFFFF@0.6 r 16px border 1px #FFFFFF@0.75 pad 8px 13px gap 6px shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] @12,324 390x1027 bg #F0ECE9 r 28px 28px 0px 0px pad 22px 20px 0px gap 14px
- [ ] "VENUE" @32,346 350x17 Poppins 11px/800 #6B6B73 ls 1.2px
- [ ] "Studio in Vermont Square" @32,369 350x30 Poppins 25px/700 #111111
- [ ] "Vermont Square" @32,409 124x30 Poppins 12px/600 #111111 bg #ECEDF1 r 14px pad 6px 12px
- [ ] "850 sq ft" @166,414 56x20 Poppins 13px/400 #6B6B73
- [ ] "★ New listing" @232,414 86x20 Poppins 13px/400 #6B6B73
- [ ] @32,452 111x84 bg #FFFFFF r 16px pad 12px gap 4px
- [ ] "Capacity" @58,488 59x16 Poppins 10.5px/700 #6B6B73 ls 0.6px uppercase
- [ ] "30" @79,508 17x17 Poppins 13.5px/700 #111111
- [ ] @151,452 111x84 bg #FFFFFF r 16px pad 12px gap 4px
- [ ] "Availability" @168,488 78x16 Poppins 10.5px/700 #6B6B73 ls 0.6px uppercase
- [ ] "Every day" @173,508 68x17 Poppins 13.5px/700 #111111
- [ ] @271,452 111x84 bg #FFFFFF r 16px pad 12px gap 4px
- [ ] "Min. hours" @292,488 68x16 Poppins 10.5px/700 #6B6B73 ls 0.6px uppercase
- [ ] "2 hr min" @298,508 56x17 Poppins 13.5px/700 #111111
- [ ] "ABOUT THE SPACE" @32,550 350x34 Poppins 13px/600 #6B6B73 ls 1.3px pad 14px 4px 0px 0px
- [ ] "Bright corner studio with big windows. Good for workshops, s" @32,598 350x47 Poppins 15px/400 #333333
- [ ] "GREAT FOR" @32,658 350x34 Poppins 13px/600 #6B6B73 ls 1.3px pad 14px 4px 0px 0px
- [ ] "Birthday celebration" @32,706 170x37 Poppins 14px/400 #111111 bg #ECEDF1 r 18px pad 8px 14px
- [ ] "Drinks & mixer" @210,706 126x37 Poppins 14px/400 #111111 bg #ECEDF1 r 18px pad 8px 14px
- [ ] "Community meetup" @32,751 170x37 Poppins 14px/400 #111111 bg #ECEDF1 r 18px pad 8px 14px
- [ ] "Networking event" @210,751 149x37 Poppins 14px/400 #111111 bg #ECEDF1 r 18px pad 8px 14px
- [ ] "Live performance" @32,796 150x37 Poppins 14px/400 #111111 bg #ECEDF1 r 18px pad 8px 14px
- [ ] "WHAT'S INCLUDED" @32,847 350x34 Poppins 13px/600 #6B6B73 ls 1.3px pad 14px 4px 0px 0px
- [ ] button "Submit an Offer · $55 / hour" @28,628 358x54 Poppins 16px/600 #FFFFFF bg #A5391C r 27px pad 0px 22px gap 6px shadow rgba(0, 0, 0, 0.22) 0px 8px 24px 0px transition transform 0.15s
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s
- [ ] @12,12 390x844 bg #28160E@0.32 backdrop blur(3px)
- [ ] @12,181 390x675 bg #FFFFFF r 28px 28px 0px 0px pad 12px 20px 34px shadow rgba(0, 0, 0, 0.2) 0px -10px 40px 0px anim jlPop 0.3s cubic-bezier(0.4, 0, 0.2, 1)
- [ ] @187,193 40x5 bg #D5D5DA r 3px
- [ ] "Submit an Offer" @32,208 350x30 Poppins 20px/700 #111111
- [ ] "Tell the Studio in Vermont Square what you want to throw and" @32,242 350x38 Poppins 13px/400 #6B6B73
- [ ] @32,291 350x58 bg #F6F6F8 r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] input @81,308 284x25 Poppins 15px/400 #111111 pad 0px 0px 0px 1px
- [ ] "How long?" @32,365 196x24 Poppins 16px/400 #111111
- [ ] button "−" @242,359 36x36 Poppins 20px/400 #111111 bg #ECEDF1 r 18px
- [ ] "2 hr" @292,365 40x24 Poppins 16px/700 #111111
- [ ] button "+" @346,359 36x36 Poppins 20px/400 #111111 bg #ECEDF1 r 18px
- [ ] @32,408 350x48 bg #E6E2DE r 24px pad 4px gap 4px
- [ ] button "Day" @36,412 111x40 Poppins 14px/500 #6B6B73 r 20px
- [ ] button "Afternoon" @151,412 111x40 Poppins 14px/500 #6B6B73 r 20px
- [ ] button "Evening" @267,412 111x40 Poppins 14px/600 #111111 bg #FFFFFF r 20px shadow rgba(0, 0, 0, 0.08) 0px 2px 6px 0px
- [ ] @32,466 350x58 bg #F6F6F8 r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] "$" @49,484 10x23 Poppins 15px/700 #8B8B93
- [ ] input @71,483 294x25 Poppins 15px/400 #111111 pad 1px 2px
- [ ] @32,532 350x76 bg #F6F6F8 r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] textarea @49,533 316x74 Poppins 15px/400 #111111 pad 14px 0px
- [ ] button @32,614 350x53 Poppins 16px/400 #111111 pad 7px 0px gap 10px
- [ ] @32,621 22x22 bg #A5391C r 6px border 2px #A5391C
- [ ] "I'll ticket this through JoinLinks. No platform fees on your" @64,621 318x39 Poppins 14px/400 #111111
- [ ] button @32,668 350x36 Poppins 16px/400 #111111 pad 7px 0px gap 10px
- [ ] @32,675 22x22 r 6px border 2px #C9C9CF
- [ ] "It's a private event, no tickets needed." @64,675 261x20 Poppins 14px/400 #111111
- [ ] @32,712 350x55 bg #FBF3EF r 14px pad 10px 12px gap 8px
- [ ] "If the host accepts, JoinLinks adds a 10% booking fee. You s" @61,722 309x35 Poppins 12.5px/400 #5E554F
- [ ] button "Send offer" @32,777 350x50 Poppins 15px/600 #FFFFFF bg #A5391C r 25px pad 0px 22px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] "This is just an offer. No payment is collected." @32,827 350x28 Poppins 12px/400 #6B6B73 pad 10px 0px 0px

### 13.4 Venue listed confirmation [P2]

- Note: No dev screen: Needs a submitted listing.
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_listed.png`

Changes (current dev -> target):

- [ ] Green check, "Your space is listed", review note, "Share on the feed", "Share to Instagram or friends", "View my listing". Needs a submitted listing.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] image @12,12 390x320 r 0px fit cover
- [ ] button @24,66 44x44 Poppins 16px/400 #111111 bg #FFFFFF@0.6 r 22px border 1px #FFFFFF@0.75 shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] @12,304 390x327 bg #F0ECE9 r 28px 28px 0px 0px pad 22px 20px 0px gap 12px
- [ ] @32,276 56x56 bg #1B7F4B r 28px border 4px #F0ECE9
- [ ] "Your space is listed" @32,344 350x30 Poppins 25px/700 #111111
- [ ] "Vermont Square Studio is in review and will go live soon. Li" @32,386 350x68 Poppins 15px/400 #6B6B73
- [ ] button "Share on the feed" @32,472 350x50 Poppins 15px/600 #FFFFFF bg #A5391C r 25px pad 0px 22px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] button "Share to Instagram or friends" @32,534 350x50 Poppins 15px/600 #A5391C bg #F6DED3 r 25px pad 0px 22px gap 6px transition transform 0.15s
- [ ] button "View my listing" @32,596 350x35 Poppins 15px/400 #6B6B73 pad 6px
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

## Part 14: Inbox and chat

### 14.1 Inbox / Activity [P1]

- Dev build: `ba/dev_activity.png`
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_activity.png`

Changes (current dev -> target):

- [ ] Final groups into NEEDS YOU (actionable: "Post Thursday Trivia for Dec 10? Post / Skip / End series", "3 people want to join", "2 friend requests" with red dots), YOUR LINKS ("Time changed · Chill by the Pool - Now starts 30 min later. Same spot."), and EARLIER. Dev has YOUR LINKS / EARLIER with no actions.
- [ ] Rows need real avatars or Link thumbnails. Dev uses initials bubbles (VH, LH, AR).
- [ ] Inline actions ("Post / Skip / End series") are missing in dev.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] "NEEDS YOU" @28,34 77x18 Poppins 12px/700 #8A7F78 ls 1.2px
- [ ] button @360,28 30x30 Poppins 16px/400 #111111
- [ ] @28,90 44x44 bg #F6DED3 r 12px
- [ ] "for Dec 10?" @86,68 274x22 Poppins 16px/400 #111111
- [ ] "Post Thursday Trivia" @86,68 168x23 Poppins 16px/700 #111111
- [ ] "Repeating weekly" @86,93 274x21 Poppins 14px/400 #6B6B73
- [ ] button "Post" @86,121 33x35 Poppins 15px/700 #A5391C pad 6px 0px
- [ ] button "Skip" @143,121 32x35 Poppins 15px/600 #8A7F78 pad 6px 0px
- [ ] button "End series" @200,121 77x35 Poppins 15px/600 #8A7F78 pad 6px 0px
- [ ] button @12,168 390x68 Poppins 16px/400 #111111 pad 12px 16px gap 14px
- [ ] image @28,180 44x44 r 22px fit cover
- [ ] "3 people want to join" @86,179 169x23 Poppins 16px/700 #111111
- [ ] "Inglewood Bible Study" @86,204 274x19 Poppins 14px/400 #6B6B73
- [ ] button @12,236 390x68 Poppins 16px/400 #111111 pad 12px 16px gap 14px
- [ ] image @28,248 44x44 r 22px fit cover
- [ ] "1 person wants to join" @86,247 175x23 Poppins 16px/700 #111111
- [ ] "The Saturday Hike Crew" @86,272 274x19 Poppins 14px/400 #6B6B73
- [ ] button @12,304 390x72 Poppins 16px/400 #111111 pad 12px 16px gap 14px
- [ ] image @28,316 32x32 r 50% fit cover
- [ ] @40,328 36x36 r 50% border 2px #F0ECE9
- [ ] image @42,330 32x32 r 50% fit cover
- [ ] "2 friend requests" @86,317 137x23 Poppins 16px/700 #111111
- [ ] "Lyssa Janel and Simi" @86,342 274x19 Poppins 14px/400 #6B6B73
- [ ] "YOUR LINKS" @28,398 82x18 Poppins 12px/700 #8A7F78 ls 1.2px
- [ ] button @12,419 390x75 Poppins 16px/400 #111111 pad 12px 16px gap 14px
- [ ] image @28,431 44x44 r 12px fit cover
- [ ] "· Chill by the Pool" @86,435 274x22 Poppins 16px/400 #111111
- [ ] "Time changed" @86,434 118x23 Poppins 16px/700 #111111
- [ ] "Now starts 30 min later. Same spot." @86,459 274x19 Poppins 14px/400 #6B6B73
- [ ] button @12,494 390x89 Poppins 16px/400 #111111 pad 12px 16px gap 14px
- [ ] image @28,513 44x44 r 12px fit cover
- [ ] "· Soundroom:002 House Music" @86,506 274x43 Poppins 16px/400 #111111
- [ ] "New update from the host" @86,505 212x23 Poppins 16px/700 #111111
- [ ] "Tap to read it" @86,552 274x19 Poppins 14px/400 #6B6B73
- [ ] "EARLIER" @28,605 55x18 Poppins 12px/700 #8A7F78 ls 1.2px
- [ ] button @12,626 390x68 Poppins 16px/400 #111111 pad 12px 16px gap 14px
- [ ] image @28,638 44x44 r 50% fit cover
- [ ] "sent you a message" @86,638 274x22 Poppins 16px/400 #111111
- [ ] "Dee" @86,638 31x23 Poppins 16px/700 #111111
- [ ] "1h" @86,663 274x19 Poppins 14px/400 #6B6B73
- [ ] button @12,694 390x89 Poppins 16px/400 #111111 pad 12px 16px gap 14px
- [ ] image @28,717 44x44 r 50% fit cover
- [ ] "invited you to Oh My Gourd, It's Fall!" @86,706 274x43 Poppins 16px/400 #111111
- [ ] "Erin Wilson" @86,706 91x23 Poppins 16px/700 #111111
- [ ] "15h" @86,752 274x19 Poppins 14px/400 #6B6B73
- [ ] button @12,783 390x68 Poppins 16px/400 #111111 pad 12px 16px gap 14px
- [ ] image @28,795 44x44 r 50% fit cover
- [ ] "liked your post" @86,796 274x22 Poppins 16px/400 #111111
- [ ] "JenniferL" @86,795 75x23 Poppins 16px/700 #111111
- [ ] "1d" @86,820 274x19 Poppins 14px/400 #6B6B73
- [ ] button @12,851 390x89 Poppins 16px/400 #111111 pad 12px 16px gap 14px
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s
- [ ] @12,12 390x844 bg #28160E@0.32 backdrop blur(3px)
- [ ] @12,472 390x385 bg #FFFFFF r 28px 28px 0px 0px pad 12px 20px 34px shadow rgba(0, 0, 0, 0.2) 0px -10px 40px 0px anim jlPop 0.3s cubic-bezier(0.4, 0, 0.2, 1)
- [ ] @187,484 40x5 bg #D5D5DA r 3px
- [ ] @32,499 350x66 bg #F6F6F8 r 18px pad 6px gap 12px
- [ ] image @38,505 54x54 r 12px fit cover
- [ ] "Soundroom:002 House Music" @104,509 272x23 Poppins 15px/700 #111111
- [ ] "Sat Sep 19 · 7:00 PM · Leimert Park" @104,535 272x20 Poppins 13px/400 #6B6B73
- [ ] button @32,583 85x95 Poppins 16px/400 #111111 gap 7px
- [ ] @45,583 58x58 bg #A5391C r 29px
- [ ] "Post to feed" @39,648 71x15 Poppins 12px/600 #111111
- [ ] button @121,583 85x95 Poppins 16px/400 #111111 gap 7px
- [ ] "Instagram Story" @121,648 85x30 Poppins 12px/600 #111111
- [ ] button @209,583 85x95 Poppins 16px/400 #111111 gap 7px
- [ ] @222,583 58x58 bg #ECEDF1 r 29px
- [ ] "Copy link" @223,648 57x15 Poppins 12px/600 #111111
- [ ] button @298,583 85x95 Poppins 16px/400 #111111 gap 7px
- [ ] @311,583 58x58 bg #ECEDF1 r 29px
- [ ] "Contacts" @312,648 56x15 Poppins 12px/600 #111111
- [ ] "Send to" @32,706 350x21 Poppins 14px/600 #6B6B73
- [ ] button @32,737 62x82 Poppins 16px/400 #111111 gap 6px
- [ ] image @34,737 58x58 r 50% fit cover
- [ ] "Dee" @51,801 23x18 Poppins 12px/400 #111111
- [ ] button @108,737 62x82 Poppins 16px/400 #111111 gap 6px
- [ ] image @110,737 58x58 r 50% fit cover
- [ ] "Jelani" @121,801 36x18 Poppins 12px/400 #111111
- [ ] button @184,737 62x82 Poppins 16px/400 #111111 gap 6px
- [ ] image @186,737 58x58 r 50% fit cover
- [ ] "Erin" @204,801 21x18 Poppins 12px/400 #111111
- [ ] button @260,737 62x82 Poppins 16px/400 #111111 gap 6px
- [ ] image @262,737 58x58 r 50% fit cover
- [ ] "Carla" @275,801 33x18 Poppins 12px/400 #111111
- [ ] button @336,737 62x82 Poppins 16px/400 #111111 gap 6px
- [ ] image @338,737 58x58 r 50% fit cover
- [ ] "Lyssa" @351,801 33x18 Poppins 12px/400 #111111

Polish later:

- [ ] Section labels 11px/700 uppercase letter-spaced grey. Bold actor name + regular rest, 14px. Time 12px grey on its own line.
- [ ] Unread dot 8px #A5391C at right.

### 14.2 Inbox [P2]

- Dev build: `ba/dev_inbox.png`
- Figma: `ba/figma_inbox.png`
- Final design: `ba/final_inbox.png`

Changes (current dev -> target):

- [ ] Compose: final uses a floating orange round compose button bottom-right. Dev has a "New" pill in the header.
- [ ] Unread state: final shows bold names, a red unread dot at the right and count badges on the Messages (4) and Activity (7) tabs. Dev has none.
- [ ] Group chats show the community photo and the last message with the sender ("Marcus left the chat"). Dev rows have an empty preview line.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Inbox" @66,73 282x30 Poppins 20px/700 #111111
- [ ] button @348,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] @28,140 358x40 bg #EFE7E1 r 20px pad 2px
- [ ] @30,142 177x36 bg #FFFFFF r 18px shadow rgba(80, 40, 20, 0.08) 0px 2px 8px 0px anim ibxThumb 0.28s cubic-bezier(0.2, 0.8, 0.2, 1)
- [ ] button @30,142 177x36 Poppins 15px/600 #111111 r 18px gap 6px
- [ ] "Messages" @67,149 104x23 Poppins 15px/600 #111111
- [ ] "4" @149,151 21x18 Poppins 10.5px/700 #FFFFFF bg #E0344B r 9px border 2px #FFFFFF pad 0px 5px
- [ ] button @207,142 177x36 Poppins 15px/500 #8A7F78 r 18px gap 6px
- [ ] "Activity" @255,149 82x23 Poppins 15px/500 #8A7F78
- [ ] "7" @317,151 20x18 Poppins 10.5px/700 #FFFFFF bg #E0344B r 9px border 2px #EFE7E1 pad 0px 5px
- [ ] button "Need help?" @12,186 390x32 Poppins 13px/400 #8A7F78 pad 6px 16px gap 6px
- [ ] "Message the JL Team" @185,192 142x20 Poppins 13px/700 #A5391C
- [ ] button @12,224 390x72 Poppins 16px/400 #111111 pad 10px 16px gap 14px
- [ ] image @28,234 52x52 r 50% fit cover
- [ ] "The Good Company Collective" @94,237 234x21 Poppins 16px/700 #111111
- [ ] "Marcus left the chat" @94,261 234x21 Poppins 14px/400 #111111
- [ ] "19m" @362,242 24x18 Poppins 12px/400 #6B6B73
- [ ] button @12,296 390x72 Poppins 16px/400 #111111 pad 10px 16px gap 14px
- [ ] image @28,306 52x52 r 50% fit cover
- [ ] "Inland Empire Community" @94,309 234x21 Poppins 16px/700 #111111
- [ ] "I'm still undecided. Unfortunately" @94,333 234x21 Poppins 14px/400 #111111
- [ ] "12h" @368,314 18x18 Poppins 12px/400 #6B6B73
- [ ] button @12,368 390x72 Poppins 16px/400 #111111 pad 10px 16px gap 14px
- [ ] image @28,378 52x52 r 50% fit cover
- [ ] "Dee" @94,381 234x21 Poppins 16px/700 #111111
- [ ] "Are you pulling up to the hike Saturday?" @94,405 234x21 Poppins 14px/400 #111111
- [ ] "1h" @374,386 12x18 Poppins 12px/400 #6B6B73
- [ ] button @12,440 390x72 Poppins 16px/400 #111111 pad 10px 16px gap 14px
- [ ] image @28,450 52x52 r 50% fit cover
- [ ] "Erin Wilson" @94,453 234x21 Poppins 16px/600 #111111
- [ ] "Shared a Link: Oh My Gourd, It's Fall!" @94,477 234x21 Poppins 14px/400 #6B6B73
- [ ] "15h" @367,458 19x18 Poppins 12px/400 #6B6B73
- [ ] button @12,512 390x72 Poppins 16px/400 #111111 pad 10px 16px gap 14px
- [ ] image @28,522 52x52 r 50% fit cover
- [ ] "Dating in LA is hard" @94,525 234x21 Poppins 16px/700 #111111
- [ ] "Shared a TikTok" @94,549 234x21 Poppins 14px/400 #111111
- [ ] "18h" @367,530 19x18 Poppins 12px/400 #6B6B73
- [ ] button @12,584 390x72 Poppins 16px/400 #111111 pad 10px 16px gap 14px
- [ ] image @28,594 52x52 r 50% fit cover
- [ ] "Bible Study 9/8" @94,597 234x21 Poppins 16px/600 #111111
- [ ] "Welcome to Bible Study 9/8! Introduce yourself, let the chat" @94,621 234x21 Poppins 14px/400 #6B6B73
- [ ] "2d" @371,602 15x18 Poppins 12px/400 #6B6B73
- [ ] button @12,656 390x72 Poppins 16px/400 #111111 pad 10px 16px gap 14px
- [ ] image @28,666 52x52 r 50% fit cover
- [ ] "Game Night: The Creator Link Up" @94,669 234x21 Poppins 16px/600 #111111
- [ ] "Shared a Link" @94,693 234x21 Poppins 14px/400 #6B6B73
- [ ] "5d" @370,674 16x18 Poppins 12px/400 #6B6B73
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s
- [ ] button @328,688 56x56 Poppins 16px/400 #111111 bgimg linear-gradient(135deg, rgb(194, 82, 43), rgb(165, 57, 28)) r 28px shadow rgba(165, 57, 28, 0.35) 0px 10px 24px 0px, rgba(0, 0, 0, 0.12) 0px 2px

Polish later:

- [ ] Title "Inbox" 20px/700. Tabs 15px: active 600 #111 on white, inactive 500 #8A7F78. Badges 10.5px/700 white on #E0344B, radius 9px.
- [ ] Row name 16px/700 (unread) or 600 (read). Preview 14px/400 (#111 unread, #6B6B73 read). Time 12px/400 #6B6B73.
- [ ] "Need help? Message the JL Team" line is 13px, link 700 #A5391C. It matches dev.

### 14.3 Chat thread [P2]

- Dev build: `ba/dev_thread.png`
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_thread.png`

Changes (current dev -> target):

- [ ] Final adds a "Turn on notifications for this chat only / Turn on" banner under the header (dismissible X). Dev has none.
- [ ] Composer: final is one pill with "+" left, "Message" and a round orange mic/send right. Dev has separate "+" and mic circles plus a faded send circle.
- [ ] Header right: final shows a bell (chat notifications). Dev shows a 3-dot menu.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] button @70,66 278x45 Poppins 16px/400 #111111 gap 10px
- [ ] image @70,69 38x38 r 50% fit cover
- [ ] "Dee" @118,66 230x24 Poppins 16px/600 #111111
- [ ] "Personal chat" @118,93 230x18 Poppins 12px/400 #6B6B73
- [ ] button @348,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] @28,125 358x60 bg #FFFFFF r 18px pad 12px 12px 12px 14px gap 11px shadow rgba(80, 40, 20, 0.07) 0px 4px 14px 0px
- [ ] @42,137 36x36 bg #F6DED3 r 18px
- [ ] "Turn on notifications for this chat only" @89,136 143x37 Poppins 13.5px/700 #111111
- [ ] button "Turn on" @257,137 82x36 Poppins 13px/600 #FFFFFF bg #A5391C r 18px pad 0px 16px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] button @350,139 24x32 Poppins 16px/400 #111111 pad 4px
- [ ] "Are you pulling up to the hike Saturday?" @26,195 275x62 Poppins 15px/400 #111111 bg #FFFFFF r 20px pad 10px 14px shadow rgba(0, 0, 0, 0.05) 0px 1px 4px 0px
- [ ] @24,772 366x58 bg #FFFFFF@0.6 r 29px border 1px #FFFFFF@0.75 pad 0px 6px 0px 18px gap 8px shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] button @43,783 36x36 Poppins 16px/400 #111111 bg #F6DED3 r 18px
- [ ] input @87,789 242x25 Poppins 15px/400 #111111 pad 1px 2px
- [ ] button @337,778 46x46 Poppins 16px/400 #111111 bg #A5391C r 23px
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

Polish later:

- [ ] Their bubble: white, radius 18px, 14px text. My bubble: #A5391C white text. Sizes match dev; keep.

## Part 15: Profile and settings

### 15.1 Profile [P2]

- Dev build: `ba/dev_profile.png`
- Figma: `ba/figma_profile.png`
- Final design: `ba/final_profile.png`

Changes (current dev -> target):

- [ ] Add the bio line under the name ("Building JoinLinks. Always down for a new spot.") and the verified badge next to the name.
- [ ] Remove "IRL Friends 0" and "My donations" rows from the profile body. Final has only Edit/Share, the Your communities card, then Photos/Links/Posts.
- [ ] Level / points card: dev shows "Level... Points to next level: 5" at the bottom. Final does not show it on Profile (rewards live in menu).
- [ ] Photos grid: final is 3-up with an "add" tile. Dev shows a single add tile.
- [ ] First-run coach mark ("1 of 3 Make it yours") overlays the dev profile.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] "@mindofterence" @130,74 155x28 Poppins 18px/600 #111111
- [ ] button @348,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] image @35,129 86x86 r 43px fit cover
- [ ] button @96,188 28x28 Poppins 16px/400 #111111 bg #A5391C r 14px border 3px #F4F1EE
- [ ] "Terence" @142,157 240x30 Poppins 20px/700 #111111 gap 6px
- [ ] "Building JoinLinks. Always down for a new spot." @32,230 350x20 Poppins 14px/400 #111111
- [ ] "IG @mindofterence" @32,254 350x21 Poppins 14px/600 #A5391C
- [ ] button "Edit profile" @32,289 171x44 Poppins 14.5px/700 #FFFFFF bg #A5391C r 22px gap 7px shadow rgba(165, 57, 28, 0.25) 0px 6px 16px 0px
- [ ] button "Share profile" @211,289 171x44 Poppins 14.5px/700 #A5391C bg #FFFFFF r 22px gap 7px shadow rgba(80, 40, 20, 0.08) 0px 4px 14px 0px
- [ ] button @32,349 350x58 Poppins 16px/400 #111111 bg #FFFFFF r 20px pad 10px 14px 10px 10px gap 11px shadow rgba(0, 0, 0, 0.06) 0px 2px 12px 0px
- [ ] image @42,361 34x34 r 17px fit cover
- [ ] image @64,361 34x34 r 17px fit cover
- [ ] image @86,361 34x34 r 17px fit cover
- [ ] image @108,361 34x34 r 17px fit cover
- [ ] "Your communities" @153,359 187x20 Poppins 15px/700 #111111
- [ ] "Inglewood Bible Study, The Saturday Hike Crew" @153,381 130x17 Poppins 12.5px/400 #8A7F78
- [ ] "+5 more" @287,381 53x17 Poppins 12.5px/600 #A5391C
- [ ] button "Photos" @38,423 88x45 Poppins 15px/600 #111111 border 0px 0px 2px #111111 pad 10px 18px
- [ ] button "Links" @177,423 73x45 Poppins 15px/500 #8E8E96 pad 10px 18px
- [ ] button "Posts" @300,423 76x45 Poppins 15px/500 #8E8E96 pad 10px 18px
- [ ] button @14,472 127x127 Poppins 16px/400 #111111 r 6px
- [ ] image @14,472 127x127 r 0px fit cover
- [ ] button @144,472 127x127 Poppins 16px/400 #111111 r 6px
- [ ] image @144,472 127x127 r 0px fit cover
- [ ] button @273,472 127x127 Poppins 16px/400 #111111 r 6px
- [ ] image @273,472 127x127 r 0px fit cover
- [ ] button @14,602 127x127 Poppins 16px/400 #111111 bg #ECEDF1 r 6px
- [ ] @28,760 358x70 bg #FFFFFF@0.6 r 35px border 1px #FFFFFF@0.75 pad 0px 10px shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] button @41,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] button @112,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] button @183,771 48x48 Poppins 16px/400 #111111
- [ ] @183,776 48x38 bg #A5391C r 19px shadow rgba(165, 57, 28, 0.4) 0px 4px 12px 0px
- [ ] button @234,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] button @305,767 68x56 Poppins 16px/400 #111111 gap 3px
- [ ] image @324,779 30x30 r 15px fit cover
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

Polish later:

- [ ] Handle header 18px/600. Name 20px/700. IG link 14px/600 #A5391C.
- [ ] Edit profile / Share profile: 14.5px/700, radius 22px. Edit is white on #A5391C, Share is #A5391C on white.
- [ ] Your communities 15px/700, "+5 more" 12.5px/600 #A5391C. Tabs 15px: active 600 #111, inactive 500 #8E8E96.

### 15.2 Edit profile [P2]

- Dev build: `ba/dev_editprof.png`
- Figma: Not capturednot in Figma
- Final design: `ba/final_editprof.png`

Changes (current dev -> target):

- [ ] Field order in final: Name, Handle, Birthday (locked), Occupation, College, Instagram, Bio, Photos (with MAIN tag), then "Update my algorithm" and "Get verified" rows, then a "Save profile" button. Dev: Name, Handle, Instagram, Birthday, Occupation... Move Instagram below College.
- [ ] Add the College field ("Search your college"). It is missing in dev.
- [ ] Photo change: final uses a text link "Change profile photo" (14px/700 #A5391C) under the avatar. Dev uses a grey bordered button.
- [ ] Remove the "Available" green helper under handle unless the handle changed.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Edit profile" @148,74 96x28 Poppins 18px/600 #111111
- [ ] button "Save" @325,70 65x36 Poppins 13px/600 #FFFFFF bg #A5391C r 18px pad 0px 16px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] image @158,133 98x98 r 43px fit cover
- [ ] button "Change profile photo" @131,244 152x21 Poppins 14px/700 #A5391C
- [ ] "YOUR NAME" @28,265 358x30 Poppins 13px/600 #6B6B73 ls 1.3px pad 10px 4px 0px
- [ ] @28,301 358x58 bg #FFFFFF r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] input @45,317 324x25 Poppins 15px/400 #111111 pad 1px 2px
- [ ] "HANDLE" @28,365 358x30 Poppins 13px/600 #6B6B73 ls 1.3px pad 10px 4px 0px
- [ ] @28,400 358x58 bg #FFFFFF r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] "@" @45,414 22x30 Poppins 20px/600 #A5391C
- [ ] input @79,417 290x25 Poppins 15px/400 #111111 pad 1px 2px
- [ ] "BIRTHDAY" @28,464 358x30 Poppins 13px/600 #6B6B73 ls 1.3px pad 10px 4px 0px
- [ ] @28,500 358x58 bg #ECE7E3 r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] "March 1999" @77,517 292x24 Poppins 16px/400 #6B6B73
- [ ] "Contact the JL Team to change" @28,562 358x23 Poppins 12.5px/400 #8A7F78 pad 4px 6px 0px
- [ ] "OCCUPATION" @28,591 358x30 Poppins 13px/600 #6B6B73 ls 1.3px pad 10px 4px 0px
- [ ] @28,626 358x58 bg #FFFFFF r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] input @45,643 324x25 Poppins 15px/400 #111111 pad 1px 2px
- [ ] "0/30" @28,688 358x18 Poppins 12px/400 #6B6B73 pad 0px 6px
- [ ] "COLLEGE" @28,702 358x30 Poppins 13px/600 #6B6B73 ls 1.3px pad 10px 4px 0px
- [ ] @28,737 358x58 bg #FFFFFF r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] input @79,754 290x25 Poppins 15px/400 #111111 pad 1px 2px
- [ ] "INSTAGRAM" @28,801 358x30 Poppins 13px/600 #6B6B73 ls 1.3px pad 10px 4px 0px
- [ ] @28,837 358x58 bg #FFFFFF r 18px border 1px #DDD6D0 pad 0px 16px gap 12px shadow rgba(80, 40, 20, 0.04) 0px 2px 8px 0px
- [ ] input @79,853 290x25 Poppins 15px/400 #111111 pad 1px 2px
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

Polish later:

- [ ] Labels 13px/600 #6B6B73 uppercase. Inputs: white fill, no visible border, radius about 16px. Dev uses a 1px brown border on every field.
- [ ] Header Save 13px/600 white on #A5391C, radius 18px. Bottom Save profile 15px/600, radius 25px.
- [ ] Birthday locked field is greyed with a lock icon and "Contact the JL Team to change" 12.5px #8A7F78. It matches dev, but final shows the value ("March 1999").

### 15.3 Memberships [P2]

- Dev build: `ba/dev_memberships.png`
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_memberships.png`

Changes (current dev -> target):

- [ ] Final lists PAID memberships only (cover thumb, "The Blackout Game Night", "$10/mo · Renews Jan 5"). Dev lists every community you are in, plus a JoinLinks+ row. Free community membership belongs on Profile > Your communities, not here.
- [ ] Remove the "Community memberships" header.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Memberships" @144,74 125x28 Poppins 18px/600 #111111
- [ ] @28,126 358x62 bg #FFFFFF@0.78 r 20px border 1px #A5391C@0.06 shadow rgba(255, 255, 255, 0.7) 0px 1px 0px 0px inset, rgba(80, 40, 20, 0.06) backdrop blur(16px) saturate(1.3)
- [ ] button @29,127 356x60 Poppins 16px/400 #111111 pad 8px 16px gap 14px
- [ ] image @45,137 40x40 r 20px fit cover
- [ ] "The Blackout Game Night" @99,135 238x24 Poppins 16px/600 #111111
- [ ] "$10/mo · Renews Jan 5" @99,159 238x20 Poppins 13px/400 #6B6B73
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

Polish later:

- [ ] Row: 44px rounded-square thumbnail, title 15px/600, sub 12.5px grey, chevron #B8B8BE.

### 15.4 Rewards [P2]

- Dev build: `ba/dev_rewards.png`
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_rewards.png`

Changes (current dev -> target):

- [ ] Final hero: "1,850 points", big headline "You have a free ticket waiting.", friend faces "You pulled up to 7 events this year". Dev hero is a plain "120 points / Available to redeem" card.
- [ ] Final rewards are a 2-column image card grid (Free ticket, Boost, An hour on us, JoinLinks+ for a month) with a points tag on each image and "Redeem" or "N to go". Dev is a single-column text list.
- [ ] Tabs: final uses text tabs with an underline (Redeem / My status / Earn). Dev uses a grey segmented control.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Rewards" @167,74 79x28 Poppins 18px/600 #111111
- [ ] button "Redeem" @32,118 61x44 Poppins 14.5px/700 #111111 border 0px 0px 2.5px #111111 pad 10px 0px
- [ ] button "My status" @113,118 71x44 Poppins 14.5px/500 #8A7F78 border 0px 0px 2.5px #8A7F78 pad 10px 0px
- [ ] button "Earn" @204,118 32x44 Poppins 14.5px/500 #8A7F78 border 0px 0px 2.5px #8A7F78 pad 10px 0px
- [ ] "1,850 points" @32,182 79x18 Poppins 13px/700 #111111
- [ ] "You have a free ticket waiting." @32,207 350x62 Poppins 27px/800 #111111 ls -0.4px
- [ ] image @32,281 30x30 r 15px fit cover
- [ ] image @53,281 30x30 r 15px fit cover
- [ ] image @74,281 30x30 r 15px fit cover
- [ ] image @95,281 30x30 r 15px fit cover
- [ ] "You pulled up to 7 events this year" @135,286 221x20 Poppins 13px/400 #5E554F
- [ ] "REDEEM" @32,343 350x18 Poppins 12px/700 #8A7F78 ls 1.2px
- [ ] button @28,370 173x231 Poppins 16px/400 #111111 bg #FFFFFF r 16px shadow rgba(0, 0, 0, 0.06) 0px 1px 4px 0px
- [ ] @28,370 173x112 bgimg url("http://localhost:8799/jl/ev_mingle.jpg")
- [ ] "FREE" @86,406 57x26 Poppins 26px/800 #FFFFFF ls -0.5px
- [ ] "TICKET" @86,436 57x10 Poppins 10px/700 #FFFFFF ls 1.8px
- [ ] "1,000 PTS" @36,378 70x23 Poppins 11px/800 #111111 ls 0.3px bg #FFFFFF r 9px pad 3px 8px
- [ ] "Free ticket" @40,494 149x21 Poppins 14px/700 #111111
- [ ] "Any JoinLinks-ticketed event" @40,517 149x30 Poppins 11.5px/400 #7A7069
- [ ] "Redeem →" @40,564 149x26 Poppins 12px/700 #A5391C pad 8px 0px 0px
- [ ] button @213,370 173x231 Poppins 16px/400 #111111 bg #FFFFFF r 16px shadow rgba(0, 0, 0, 0.06) 0px 1px 4px 0px
- [ ] @213,370 173x112 bg #F6DED3
- [ ] @225,379 149x80 bg #FFFFFF r 12px pad 8px 9px shadow rgba(0, 0, 0, 0.35) 0px 6px 18px 0px
- [ ] image @234,387 18x18 r 9px fit cover
- [ ] "You" @258,391 19x10 Poppins 9.5px/700 #111111
- [ ] "PROMOTED" @317,392 48x9 Poppins 8.5px/700 #8A7F78
- [ ] @234,411 120x5 bg #EDE6E0 r 3px
- [ ] @234,419 84x5 bg #EDE6E0 r 3px
- [ ] "248" @251,436 19x10 Poppins 10px/700 #111111
- [ ] "31" @295,436 10x10 Poppins 10px/700 #111111
- [ ] "▲ 2,000 reach" @313,431 52x20 Poppins 10px/700 #1B7F4B gap 2px
- [ ] "2,000 PTS" @221,378 72x23 Poppins 11px/800 #111111 ls 0.3px bg #FFFFFF r 9px pad 3px 8px
- [ ] "Boost" @225,494 149x21 Poppins 14px/700 #111111
- [ ] "An event, community or post, up to 2,000 people in its own f" @225,517 149x45 Poppins 11.5px/400 #7A7069
- [ ] "150 to go" @225,564 149x26 Poppins 12px/700 #8A7F78 pad 8px 0px 0px
- [ ] button @28,613 173x252 Poppins 16px/400 #111111 bg #FFFFFF r 16px shadow rgba(0, 0, 0, 0.06) 0px 1px 4px 0px
- [ ] @28,613 173x112 bgimg url("http://localhost:8799/jl/venue_blume.jpg")
- [ ] "1 HR" @90,656 49x26 Poppins 26px/800 #FFFFFF ls -0.5px
- [ ] "4,000 PTS" @36,621 73x23 Poppins 11px/800 #111111 ls 0.3px bg #FFFFFF r 9px pad 3px 8px
- [ ] "An hour on us" @40,737 149x21 Poppins 14px/700 #111111
- [ ] "Book any venue, DJ, photographer or service and we cover an " @40,760 149x60 Poppins 11.5px/400 #7A7069
- [ ] "2,150 to go" @40,828 149x26 Poppins 12px/700 #8A7F78 pad 8px 0px 0px
- [ ] button @213,613 173x252 Poppins 16px/400 #111111 bg #FFFFFF r 16px shadow rgba(0, 0, 0, 0.06) 0px 1px 4px 0px
- [ ] @213,613 173x112 bg #1B1716
- [ ] "JL+" @272,652 56x34 Poppins 34px/800 #FFFFFF ls -0.5px
- [ ] "5,000 PTS" @221,621 73x23 Poppins 11px/800 #111111 ls 0.3px bg #FFFFFF r 9px pad 3px 8px
- [ ] "JoinLinks+ for a month" @225,737 149x42 Poppins 14px/700 #111111
- [ ] "Explore Links outside SoCal: New York, Atlanta, the Bay and " @225,781 149x45 Poppins 11.5px/400 #7A7069
- [ ] "3,150 to go" @225,828 149x26 Poppins 12px/700 #8A7F78 pad 8px 0px 0px
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

Polish later:

- [ ] Points tag: 9-10px/800 white on black, radius 8px, top-left of the image.
- [ ] "Redeem ->" is orange 12px/700.

### 15.5 Tweak your algorithm [P2]

- Note: Dev captured Dec 14, read-only.
- Dev build: `ba/dev_prefs.png`
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_prefs.png`

Changes (current dev -> target):

- [ ] Matches structure: "Tweak your algorithm", "What are you into?", input + Add, chips, "A little about you", Save.
- [ ] Final shows all interest chips (no "Show more"). Dev truncates with "Show more".
- [ ] Final input placeholder is "More jazz nights in Leimert". Dev reads "Type anything...". Final Add button is solid #A5391C. Dev Add is a faded salmon pill.
- [ ] Final "A little about you" is a white card with sub "Optional. Never shown on your profile." and a chevron-down. Dev is a bare row with a chevron-right.
- [ ] Remove the footer copy "You can change any of this whenever the mood changes." It is not in the final.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Tweak your algorithm" @107,74 200x28 Poppins 18px/600 #111111
- [ ] "What are you into?" @32,126 350x28 Poppins 24px/700 #111111 ls -0.4px
- [ ] "Type it or pick it. Your feed follows." @32,159 350x22 Poppins 14.5px/400 #6B6B73
- [ ] @28,194 358x48 bg #FFFFFF r 22px pad 6px 6px 6px 14px gap 10px shadow rgba(0, 0, 0, 0.07) 0px 4px 18px 0px
- [ ] input @72,206 239x25 Poppins 15px/400 #111111 pad 1px 2px
- [ ] button "Add" @321,200 59x36 Poppins 13px/600 #FFFFFF bg #A5391C r 18px pad 0px 16px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] button "Hip hop" @28,258 88x42 Poppins 14.5px/500 #111111 bg #ECEDF1 r 24px pad 10px 16px
- [ ] button "R&B" @124,258 61x42 Poppins 14.5px/500 #111111 bg #ECEDF1 r 24px pad 10px 16px
- [ ] button "Afrobeats" @193,258 103x42 Poppins 14.5px/500 #111111 bg #ECEDF1 r 24px pad 10px 16px
- [ ] button "House" @305,258 78x42 Poppins 14.5px/500 #111111 bg #ECEDF1 r 24px pad 10px 16px
- [ ] button "Day parties" @28,308 115x42 Poppins 14.5px/500 #111111 bg #ECEDF1 r 24px pad 10px 16px
- [ ] button "Brunch" @151,308 84x42 Poppins 14.5px/500 #111111 bg #ECEDF1 r 24px pad 10px 16px
- [ ] button "Game night" @243,308 119x42 Poppins 14.5px/500 #111111 bg #ECEDF1 r 24px pad 10px 16px
- [ ] button "Comedy" @28,357 95x42 Poppins 14.5px/500 #111111 bg #ECEDF1 r 24px pad 10px 16px
- [ ] button "Fitness" @131,357 83x42 Poppins 14.5px/500 #111111 bg #ECEDF1 r 24px pad 10px 16px
- [ ] button "Hiking" @221,357 77x42 Poppins 14.5px/500 #111111 bg #ECEDF1 r 24px pad 10px 16px
- [ ] button "Faith" @306,357 68x42 Poppins 14.5px/500 #111111 bg #ECEDF1 r 24px pad 10px 16px
- [ ] button "Networking" @28,407 115x42 Poppins 14.5px/500 #111111 bg #ECEDF1 r 24px pad 10px 16px
- [ ] button "Art" @151,407 53x42 Poppins 14.5px/500 #111111 bg #ECEDF1 r 24px pad 10px 16px
- [ ] button "Food" @212,407 68x42 Poppins 14.5px/500 #111111 bg #ECEDF1 r 24px pad 10px 16px
- [ ] button @28,468 358x70 Poppins 16px/400 #111111 bg #FFFFFF r 18px pad 14px 16px
- [ ] "A little about you" @44,482 235x23 Poppins 15px/600 #111111
- [ ] "Optional. Never shown on your profile." @44,505 235x19 Poppins 12.5px/400 #6B6B73
- [ ] button "Save" @28,560 358x50 Poppins 15px/600 #FFFFFF bg #A5391C r 25px pad 0px 22px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 15.6 Settings [P3]

- Dev build: `ba/dev_settings.png`
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_settings.png`

Changes (current dev -> target):

- [ ] Structure matches: Saved and liked, Location, Memberships, Notifications, Account and privacy, then Theme, then Log out.
- [ ] Remove "Admin panel" from the user settings screen. Final has no admin entry here.
- [ ] Make "Need help? Message the JL Team" one small centered line (13px, link 700 #A5391C) above the list. In dev it is a full-width bold row with a chevron.
- [ ] The Location row subtitle should show the neighborhood ("Location · Inglewood" inline in final), not "Southern California".

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Settings" @170,74 75x28 Poppins 18px/600 #111111
- [ ] button "Need help?" @28,122 358x20 Poppins 13px/400 #8A7F78 gap 6px
- [ ] "Message the JL Team" @185,122 142x20 Poppins 13px/700 #A5391C
- [ ] @28,154 358x282 bg #F6F6F8 r 20px border 1px #A5391C@0.06 shadow rgba(255, 255, 255, 0.7) 0px 1px 0px 0px inset, rgba(80, 40, 20, 0.06) backdrop blur(16px) saturate(1.3)
- [ ] button @29,155 356x56 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 14px
- [ ] "Saved and liked" @95,170 242x24 Poppins 16px/400 #111111
- [ ] button @29,211 356x56 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 14px
- [ ] "Location · Inglewood" @95,226 242x24 Poppins 16px/400 #111111
- [ ] button @29,267 356x56 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 14px
- [ ] "Memberships" @95,282 242x24 Poppins 16px/400 #111111
- [ ] button @29,323 356x56 Poppins 16px/400 #111111 border 0px 0px 1px #111111 pad 8px 16px gap 14px
- [ ] "Notifications" @95,338 242x24 Poppins 16px/400 #111111
- [ ] button @29,379 356x56 Poppins 16px/400 #111111 pad 8px 16px gap 14px
- [ ] "Account and privacy" @95,395 242x24 Poppins 16px/400 #111111
- [ ] "Theme" @101,456 44x19 Poppins 12.5px/600 #5E554F
- [ ] @153,450 160x32 bg #F6F6F8 r 14px pad 3px
- [ ] button "Light" @156,453 52x26 Poppins 12px/600 #8A8F98 r 11px pad 0px 11px
- [ ] button "Dark" @208,453 51x26 Poppins 12px/600 #8A8F98 r 11px pad 0px 11px
- [ ] button "Auto" @258,453 51x26 Poppins 12px/700 #1B1716 bg #FFFFFF r 11px pad 0px 11px shadow rgba(0, 0, 0, 0.12) 0px 1px 3px 0px
- [ ] button "Log out" @182,504 50x20 Poppins 13.5px/600 #8A7F78
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

Polish later:

- [ ] Rows in final are about 15px/500 with tinted icon tiles, and the group card radius is about 18px. Dev rows are 17px with bare outline icons.
- [ ] Theme control: a compact right-aligned pill (Light / Dark / Auto, active #A5391C) next to the "Theme" label, centered. Dev uses a full-width grey segmented bar.
- [ ] Log out is centered grey 13px under Theme. Dev puts it right-aligned on the Admin panel line.

### 15.7 Saved and liked [P3]

- Dev build: `ba/dev_saved.png`
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_saved.png`

Changes (current dev -> target):

- [ ] Final is one list per tab with one empty state ("Nothing saved yet - Tap the bookmark on a Link or the heart on a space and it lands here."). Dev splits Saved into "Links" and "Spaces" subsections, each with its own empty state.
- [ ] Segmented control: final active tab is black (#111) with white text. Dev active is white on grey.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Saved and liked" @134,74 146x28 Poppins 18px/600 #111111
- [ ] button "Saved" @28,122 176x39 Poppins 14px/600 #FFFFFF bg #111111 r 12px pad 9px
- [ ] button "Liked" @210,122 176x39 Poppins 14px/600 #111111 bg #FFFFFF r 12px pad 9px
- [ ] "Tap the bookmark on a Link or the heart on a space and it la" @12,165 390x227 Poppins 14px/400 #6B6B73 pad 60px 30px 40px
- [ ] "Nothing saved yet" @132,287 150x23 Poppins 16px/700 #111111
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

Polish later:

- [ ] Empty icon in final is a thin grey outline bookmark (no peach circle). Dev uses an orange icon in a peach circle.
- [ ] Empty title 15px/700, sub 13px grey, centered.

### 15.8 JoinLinks+ [P3]

- Note: No dev screen: Dev has a JoinLinks+ row in Memberships; not opened.
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_plus.png`

Changes (current dev -> target):

- [ ] Photo hero, "Pull up anywhere.", "$4.99 a month", city chips, 3 perks, "Get JoinLinks+ · $4.99/mo". Dev has a JoinLinks+ row in Memberships; not opened.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] image @12,12 390x340 r 0px fit cover
- [ ] button @24,66 44x44 Poppins 16px/400 #111111 bg #FFFFFF@0.6 r 22px border 1px #FFFFFF@0.75 shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] "JOINLINKS+" @34,209 346x20 Poppins 13px/700 #FFFFFF ls 1.4px gap 8px
- [ ] image @34,210 18x18 r 0px fit fill
- [ ] "Pull up anywhere." @34,236 346x35 Poppins 32px/800 #FFFFFF ls -0.5px
- [ ] "$4.99 a month. Cancel any time." @34,277 346x23 Poppins 15px/400 #FFFFFF
- [ ] @12,324 390x483 bg #F0ECE9 r 28px 28px 0px 0px pad 22px 20px 28px gap 0px
- [ ] "Bay Area" @32,348 90x36 Poppins 13.5px/600 #111111 bg #FFFFFF r 18px pad 8px 14px shadow rgba(0, 0, 0, 0.06) 0px 1px 4px 0px
- [ ] "Atlanta" @130,348 79x36 Poppins 13.5px/600 #111111 bg #FFFFFF r 18px pad 8px 14px shadow rgba(0, 0, 0, 0.06) 0px 1px 4px 0px
- [ ] "Houston" @217,348 85x36 Poppins 13.5px/600 #111111 bg #FFFFFF r 18px pad 8px 14px shadow rgba(0, 0, 0, 0.06) 0px 1px 4px 0px
- [ ] "New York" @310,348 91x36 Poppins 13.5px/600 #111111 bg #FFFFFF r 18px pad 8px 14px shadow rgba(0, 0, 0, 0.06) 0px 1px 4px 0px
- [ ] "Every city, not just SoCal" @34,418 346x26 Poppins 17px/700 #111111
- [ ] "The Bay, Atlanta, Houston, NY, the DMV. See what's going on " @34,447 346x41 Poppins 14px/400 #6B6B73
- [ ] "Links that repeat" @34,520 346x26 Poppins 17px/700 #111111
- [ ] "Set your dates once. Each one posts when you say yes." @34,549 346x41 Poppins 14px/400 #6B6B73
- [ ] "No weekly cap" @34,622 346x26 Poppins 17px/700 #111111
- [ ] "Post as many Links and join as many communities as you want." @34,651 346x41 Poppins 14px/400 #6B6B73
- [ ] button "Get JoinLinks+ · $4.99/mo" @32,725 350x54 Poppins 16px/600 #FFFFFF bg #A5391C r 25px pad 0px 22px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 15.9 Get verified [P3]

- Note: Dev captured Dec 14, read-only.
- Dev build: `ba/dev_verify.png`
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_verify.png`

Changes (current dev -> target):

- [ ] Matches closely: title, body, avatar, three reassurance rows. Final adds a "Take a selfie" primary button. Dev shows "Add a profile photo first..." text instead because the test user has no photo. Confirm the button appears when a photo exists.
- [ ] Avatar fallback is a purple "T" in dev. Use the brand fallback.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Get verified" @155,74 105x28 Poppins 18px/600 #111111
- [ ] "One selfie, that is it" @32,132 350x29 Poppins 24px/700 #111111
- [ ] "We match a live selfie to your profile photo. Hosts can set " @32,167 350x68 Poppins 15px/400 #6B6B73
- [ ] @141,256 132x132 r 66px border 4px #ECEDF1
- [ ] image @145,260 124x124 r 0px fit cover
- [ ] @28,404 358x202 bg #FFFFFF@0.78 r 20px border 1px #A5391C@0.06 shadow rgba(255, 255, 255, 0.7) 0px 1px 0px 0px inset, rgba(80, 40, 20, 0.06) backdrop blur(16px) saturate(1.3)
- [ ] "Nobody sees the selfie" @95,413 274x24 Poppins 16px/600 #111111
- [ ] "It is checked, then deleted." @95,437 274x20 Poppins 13px/400 #6B6B73
- [ ] "Not an ID check" @95,474 274x24 Poppins 16px/600 #111111
- [ ] "We are matching a face to a face, not reading documents." @95,498 274x39 Poppins 13px/400 #6B6B73
- [ ] "Takes about a minute" @95,554 274x24 Poppins 16px/600 #111111
- [ ] "You will know right away." @95,578 274x20 Poppins 13px/400 #6B6B73
- [ ] button "Take a selfie" @28,624 358x50 Poppins 15px/600 #FFFFFF bg #A5391C r 25px pad 0px 22px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

## Part 16: Dark mode

### 16.1 Dark mode (NEW Dec 14) [P1]

- Note: Dev dark not captured: needs a settings change.
- Note: Final spec checklist: not available for this frame.
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design (Dec 14 capture): `ba/cl14_dk_menu.png`, `ba/cl14_dk_discover.png`, `ba/cl14_dk_feed.png`

Changes (current dev -> target):

- [ ] Theme: Light / Dark / Auto. Auto follows the phone. The selected option is a white pill.
- [ ] Every unselected pill/chip in dark has a fill AND a border (never a bare outline). Orange text in dark is the light orange; the brand orange is mellow (#C2542D), with no glow.
- [ ] Dev: dark mode not checked (switching it needs a system or account setting change). Matt: audit every chip and pill against this rule.

Polish later:

- [ ] Dark captures: final_dk_v_* (tour, help, badge, sign-in sheet).

## Part 17: System states

### 17.1 Loading: skeletons and spinners [P1]

- Note: Final spec checklist: not available for this frame.
- Dev build: `ba/dev_home_mylinks.png`
- Figma: Not capturednot in Figma
- Final design: Not capturednot captured

Changes (current dev -> target):

- [ ] NEEDS DESIGN. The final design has no skeleton or spinner states (data is local).
- [ ] Dev shows grey rectangle skeletons on Home ("Popular this week" cards) and an orange spoke spinner on Past Links and Community pages (seen stuck on both).
- [ ] Recommendation: skeletons that match the final card shapes (radius 20, #EDE6E1 base with a 1.2s left-to-right shimmer at 8% white). No spinner on full pages. Time out to the error state after 8s.

### 17.2 Image placeholders / missing covers [P1]

- Dev build: `ba/dev_home.png`
- Figma: Not capturednot in Figma
- Final design: `ba/final_home.png`

Changes (current dev -> target):

- [ ] Dev renders missing images as a grey tile with a picture icon (Harbor Lane Readers) or a flat peach block with a letter (community page). The final never shows a placeholder: covers are required at create, and fallbacks are a blurred brand photo.
- [ ] Recommendation: require a cover on create. For legacy data use a #F6DED3 tile with the community's initials in #A5391C 800 (not purple), plus a blurred flyer for Links.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @26,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] image @189,70 36x36 r 0px fit fill
- [ ] button @346,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "11" @374,67 20x17 Poppins 10px/700 #FFFFFF bg #E0344B r 9px border 2px #FFFFFF pad 0px 4px
- [ ] "My" @28,134 20x20 Poppins 13px/700 #111111
- [ ] button "Links" @52,134 34x20 Poppins 13px/700 #111111
- [ ] button "Communities" @100,134 90x20 Poppins 13px/600 #A8A29E
- [ ] button @28,164 276x68 Poppins 16px/400 #111111 bg #FFFFFF r 20px pad 8px gap 12px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] image @36,172 52x52 r 12px fit cover
- [ ] "Chill by the Pool" @100,175 121x23 Poppins 15px/600 #111111
- [ ] "Sun 2:00 PM" @100,201 121x20 Poppins 13px/400 #6B6B73
- [ ] "Going" @233,183 60x30 Poppins 12px/600 #A5391C bg #F6DED3 r 14px pad 6px 12px
- [ ] button @314,164 302x68 Poppins 16px/400 #111111 bg #FFFFFF r 20px pad 8px gap 12px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] image @322,172 52x52 r 12px fit cover
- [ ] "Rooftop Day Party" @386,175 137x23 Poppins 15px/600 #111111
- [ ] "Sat Dec 5 · 2:00 PM" @386,201 137x20 Poppins 13px/400 #6B6B73
- [ ] "What's going on" @28,252 141x23 Poppins 15px/600 #111111
- [ ] "in" @155,252 14x22 Poppins 15px/600 #111111
- [ ] button @174,252 97x23 Poppins 15px/700 #A5391C gap 3px
- [ ] "Inglewood" @174,252 81x23 Poppins 15px/700 #A5391C transition opacity, transform 0.18s, 0.18s
- [ ] @28,285 290x163 bg #FFFFFF r 20px pad 14px gap 10px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] button @42,299 34x34 Poppins 16px/400 #111111
- [ ] image @42,299 34x34 r 50% fit cover
- [ ] "JenniferL" @86,306 66x20 Poppins 14px/700 #111111
- [ ] "Jazz at the World Stage Thursday. Splitting a table, who's i" @42,343 262x55 Poppins 15px/600 #111111
- [ ] button @42,407 128x26 Poppins 16px/400 #111111 gap 8px
- [ ] @42,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @44,409 22x22 r 50% fit cover
- [ ] @60,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @62,409 22x22 r 50% fit cover
- [ ] @78,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @80,409 22x22 r 50% fit cover
- [ ] "Carla" @112,411 37x18 Poppins 13px/700 #111111
- [ ] "+4" @152,411 17x18 Poppins 13px/400 #8A7F78
- [ ] button @207,411 19x19 Poppins 16px/400 #111111
- [ ] button "3" @240,410 31x20 Poppins 13px/400 #111111 gap 4px
- [ ] button @285,411 19x19 Poppins 16px/400 #111111
- [ ] @330,285 290x163 bg #FFFFFF r 20px pad 14px gap 10px shadow rgba(80, 40, 20, 0.07) 0px 4px 16px 0px
- [ ] button @344,299 34x34 Poppins 16px/400 #111111
- [ ] image @344,299 34x34 r 50% fit cover
- [ ] "Dee" @388,306 27x20 Poppins 14px/700 #111111
- [ ] "Who's down for tacos in Leimert after work? 🌮" @344,343 262x55 Poppins 15px/600 #111111
- [ ] button @344,407 152x26 Poppins 16px/400 #111111 gap 8px
- [ ] @344,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @346,409 22x22 r 50% fit cover
- [ ] @362,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @364,409 22x22 r 50% fit cover
- [ ] @380,407 26x26 r 50% border 2px #FFFFFF
- [ ] image @382,409 22x22 r 50% fit cover

### 17.3 Error / offline / retry [P1]

- Note: Final spec checklist: not available for this frame.
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: Not capturednot captured

Changes (current dev -> target):

- [ ] NEEDS DESIGN. There are no error, offline or retry states in the final, and none were observed in dev (stuck spinners instead).
- [ ] Recommendation: (1) a top banner, dark #141211 pill, "You're offline. Showing what we saved." with a wifi-off icon, auto-hiding on reconnect; (2) an inline card for a failed section: "Couldn't load this. Try again" with an orange text button; (3) failed actions (RSVP, send) show a toast "That didn't go through. Tap to retry" and keep the user's input.

### 17.4 Pull to refresh [P2]

- Note: Dev not tested.
- Note: Final spec checklist: not available for this frame.
- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: Not capturednot captured

Changes (current dev -> target):

- [ ] NEEDS DESIGN. Not in the final. Recommendation: the JL mark (20px, #A5391C) rotating with the jllogo easing while pulled, the native threshold, and a "Updated just now" toast on release.

### 17.5 Empty states (every tab) [P2]

- Dev build: `ba/dev_tickets.png`
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_empty_saved.png`

Changes (current dev -> target):

- [ ] Final empty-state pattern: a thin grey outline icon (about 28px, #B8B8BE), title 15px/700 #111, sub 13px #6B6B73, centered, no button. Examples: Tickets "No tickets yet", Saved "Nothing saved yet", Drafts "No drafts yet", Refunds "No refund requests", Liked "No likes yet", Post "This post is gone."
- [ ] Dev mixes patterns: peach circle + orange icon (Saved), a grey icon + extra Wallet row (Tickets), an illustration + "Start community" button (Discover Communities), and a bordered "No Links in this window yet." bar (Discover Today). Use the one final pattern everywhere.
- [ ] Home, Feed and Discover in the final never show empty states (they backfill with nearby content). Dev shows empty bars. Backfill instead.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] button @24,66 42x44 Poppins 16px/400 #111111 r 22px
- [ ] "Saved and liked" @134,74 146x28 Poppins 18px/600 #111111
- [ ] button "Saved" @28,122 176x39 Poppins 14px/600 #FFFFFF bg #111111 r 12px pad 9px
- [ ] button "Liked" @210,122 176x39 Poppins 14px/600 #111111 bg #FFFFFF r 12px pad 9px
- [ ] "Links" @12,165 390x33 Poppins 16.5px/700 #111111 ls 1.3px pad 8px 16px 0px
- [ ] "1" @380,177 6x20 Poppins 13px/500 #6B6B73 ls 1.3px
- [ ] @28,208 358x120 bg #FFFFFF r 20px pad 10px gap 12px shadow rgba(0, 0, 0, 0.05) 0px 2px 12px 0px
- [ ] image @38,230 76x76 r 14px fit cover
- [ ] "Soundroom:002 House Music" @126,218 173x38 Poppins 15px/700 #111111
- [ ] "Sat Sep 19th · 7pm (tentative) · Leimert Park" @126,259 173x39 Poppins 13px/400 #6B6B73
- [ ] "14 going" @126,301 173x18 Poppins 12px/400 #6B6B73
- [ ] button "RSVP" @311,250 65x36 Poppins 13px/600 #FFFFFF bg #A5391C r 18px pad 0px 16px gap 6px shadow rgba(165, 57, 28, 0.18) 0px 6px 16px 0px transition transform 0.15s
- [ ] @189,70 36x22 bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s

### 17.6 Toasts [P2]

- Dev build: Not capturednot in dev build
- Figma: Not capturednot in Figma
- Final design: `ba/final_v_toast.png`

Changes (current dev -> target):

- [ ] Final toast: a dark pill (#141211 at 88%, white 13px/600, padding 11px 18px, radius 22px) centered at the top under the status bar. It fades in and out (opacity .2s) and lasts about 2s. Copy examples: "Saved", "On for this post only", "Boost on · goes out when you post".
- [ ] Dev: no toasts observed. Saves and toggles give no feedback.

Element spec (position @x,y and size in pt on a 390-wide phone):

- [ ] image @12,12 390x542 r 0px fit contain
- [ ] button @24,66 44x44 Poppins 16px/400 #111111 bg #FFFFFF@0.6 r 22px border 1px #FFFFFF@0.75 shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] button @294,66 44x44 Poppins 16px/400 #111111 bg #FFFFFF@0.6 r 22px border 1px #FFFFFF@0.75 shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8)
- [ ] button @346,66 44x44 Poppins 16px/400 #111111 bg #FFFFFF@0.6 r 22px border 1px #FFFFFF@0.75 shadow rgba(0, 0, 0, 0.12) 0px 8px 30px 0px, rgba(255, 255, 255, 0.9) 0px 1px backdrop blur(22px) saturate(1.8) anim jlPulse, jlRing 0.48s, 0.6s cubic-bezier(0.4, 0, 0.2, 1), ease-out
- [ ] @12,554 390x880 bg #F0ECE9 r 28px 28px 0px 0px pad 22px 20px 150px gap 14px
- [ ] "Soundroom:002 House Music" @32,576 350x71 Poppins 34px/800 #111111 ls -0.3px
- [ ] "Saturday, Sep 19 · 7:00 to 10:00 PM" @61,662 321x85 Poppins 15px/400 #111111
- [ ] "TENTATIVE" @61,686 74x19 Poppins 10.5px/800 #B0761F ls 0.4px bg #FBF0DC r 7px pad 2px 7px
- [ ] "The host may still move this. RSVP and we tell you if it cha" @61,708 321x39 Poppins 13px/400 #3A312C
- [ ] "Leimert Park" @66,761 237x43 Poppins 15px/400 #111111
- [ ] "Exact address shared after you RSVP" @66,784 237x20 Poppins 13px/400 #3A312C
- [ ] button @32,817 350x43 Poppins 15px/400 #111111 gap 12px
- [ ] image @32,818 40x40 r 50% fit cover
- [ ] "Ryzshaud" @84,817 74x43 Poppins 15px/600 #111111
- [ ] "Host" @84,840 74x20 Poppins 13px/600 #3A312C
- [ ] "Saved" @167,70 80x43 Poppins 14px/500 #FFFFFF bg #141211@0.88 r 22px pad 11px 18px transition opacity 0.2s
- [ ] @28,756 358x78 bg #FFFCF9@0.88 r 32px border 1px #EADBD0@0.9 pad 8px gap 8px shadow rgba(80, 40, 20, 0.18) 0px 10px 30px 0px backdrop blur(24px) saturate(1.4)
- [ ] button "Going" @37,765 108x60 Poppins 13px/700 #1B1716 bg #FFFFFF r 22px border 1px #EADBD0 gap 3px shadow rgba(80, 40, 20, 0.12) 0px 2px 8px 0px transition transform, background, color, box-shadow 0.18s, 0.25s, 0.25s, 0.25s
- [ ] "🙌🏿" @80,773 22x22 Poppins 22px/700 #1B1716 transition transform 0.2s
- [ ] button "Maybe" @153,765 108x60 Poppins 13px/700 #1B1716 bg #FFFFFF r 22px border 1px #EADBD0 gap 3px shadow rgba(80, 40, 20, 0.12) 0px 2px 8px 0px transition transform, background, color, box-shadow 0.18s, 0.25s, 0.25s, 0.25s
- [ ] "🤔" @196,773 22x22 Poppins 22px/700 #1B1716 transition transform 0.2s
- [ ] button "Can't go" @269,765 108x60 Poppins 13px/700 #1B1716 bg #FFFFFF r 22px border 1px #EADBD0 gap 3px shadow rgba(80, 40, 20, 0.12) 0px 2px 8px 0px transition transform, background, color, box-shadow 0.18s, 0.25s, 0.25s, 0.25s
- [ ] "😔" @312,773 22x22 Poppins 22px/700 #1B1716 transition transform 0.2s

## Part 18: Motion and transitions

All animations must be disabled under reduced motion (show end state).

| Component | Selector in prototype | Properties | Duration / easing | Trigger |
|---|---|---|---|---|
| Screen push (forward) | .view.in | translateX(40px), opacity .3 -> none, 1 | 260ms ease-out | On navigating to a new screen |
| Screen pop (back) | .view.back | translateX(-30px), opacity .3 -> none, 1 | 220ms ease-out | On back |
| Bottom sheet open | .sheet | opacity 0, scale(.95) translateY(12px) -> 1, none; transform-origin 50% 100% | 300ms cubic-bezier(.4,0,.2,1) | Any sheet opens (menu, Help, badge, sign-in another way, area picker) |
| Bottom sheet close | .sheet.jl-out | -> opacity 0, scale(.97) translateY(8px) | 120ms ease-in | Tap scrim / close |
| Sheet scrim | scrim | opacity 0 -> 1 (rgba(20,10,5,.45) + blur 6px) | 250ms ease | With sheet open |
| Action sheet (+ menu, consent) | .jlup | translateY(100%) -> 0 | 320ms cubic-bezier(.22,.9,.3,1) | Open |
| List rows stagger | .jl-row | opacity 0, translateY(8px) -> 1, 0 | 380ms cubic-bezier(.4,0,.2,1), both | Rows in sheets/lists on open |
| Tour spotlight hole | #jltour hole | all (left/top/width/height); white 2px ring + rgba(12,8,6,.55) scrim | 300ms ease | Next/back step |
| Tour tip card | #jltour .jtip | top, left | 300ms ease each | Next/back step |
| Tour progress dash | .jt-d | width 6px -> 18px (active) | 250ms | Step change |
| Create mode caption (modecap) | #modecap | in: opacity 0, translate(-50%,6px) scale(.96) -> 1; then bob translateY(-3px) loop | in 380ms cubic-bezier(.2,.9,.3,1.15) delay 150ms; bob 3.2s ease-in-out delay 600ms infinite | Create screen opens |
| Create mode pill buttons | #modepill button | background, color | 200ms | Mode switch LINK/COMMUNITY/VENUE |
| Welcome slideshow | .wsl / img | each slide opacity 0->1 at 0-3%, hold to 20%, out by 24%; Ken Burns scale 1.12 -> 1.0 | 16s cycle infinite (5 slides x 3.2s) | Logged-out welcome |
| Welcome progress bars | .wbar .wb0-.wb4 | width 0 -> 100%, each segment fills in its 20% window | 16s linear infinite | Synced with slideshow |
| Splash glow | .jlglow | scale .2 -> 1.3, opacity 0 -> 1 -> .5 | 1.8s ease-out | App launch |
| Splash logo | .jllogo | scale 0 rotate(-25deg) -> 1, 0 | 600ms delay 200ms cubic-bezier(.2,1.4,.4,1) | App launch |
| Splash wordmark | .jlword span | translateY(110%), opacity 0 -> none | 450ms cubic-bezier(.2,.9,.3,1.2) | After logo |
| Splash tagline | .jltag | opacity 0 -> 1 | 500ms delay 1s | After wordmark |
| Splash mosaic tiles | .jlmos div | scale(.3) rotate(-12deg), opacity 0 -> none | 500ms cubic-bezier(.2,1.3,.4,1), staggered | Launch mosaic |
| Splash exit | splash wrapper | transform + opacity | 550ms cubic-bezier(.7,0,.3,1) | Splash dismisses |
| Photo pop-in grid (loading) | img | opacity 0 -> 1 | 500ms ease-out, delays 0, .18s ... 1.98s (180ms stagger) | Loading collage |
| Loading spinner ring | ring | rotate 360deg | 900ms linear infinite; center logo pulse scale 1 -> 1.08, 1.4s | Loading state |
| Inline spinner | svg | rotate 360deg | 800ms linear infinite | Buttons/async |
| Story upload ring | .stspin | rotate 360deg | 1s linear infinite | Story uploading |
| Toast | .toast | opacity, transform | 300ms (opacity .3s, transform .3s); reduced-motion: none | Any toast (e.g. "Add a profile photo to keep going") |
| New posts pill | red pill #E0344B | opacity 0, translateY(-14px) scale(.9) -> none | 450ms cubic-bezier(.2,.9,.3,1.2) | New posts arrive in Feed |
| Inbox tab thumb | segmented thumb | slide left/right | 280ms cubic-bezier(.2,.8,.2,1) | Messages/Activity switch |
| Dropdown / popover | menus | opacity 0, translateY(-6px) -> none | 160ms ease-out | Open dropdown |
| Popover menus (emoji, dots) | popover | opacity 0, scale(.88) -> 1 | 160ms ease-out | Open |
| Like / Going tap | [data-act=like/going].jl-pulse | scale 1 -> 1.14 -> .96 -> 1 + ring shadow 0 -> 14px rgba(165,57,28,.45->0); icon blur(6px) scale(.7) -> 1 | pulse 520ms cubic-bezier(.3,1.6,.5,1); ring 650ms ease-out; icon 360ms ease-out | Tap like/going |
| Generic tap pulse | .jl-pulse | same pulse | 480ms cubic-bezier(.4,0,.2,1); ring 600ms | Tap primary actions |
| Card wipe open | .jl-wipe | clip-path inset(0 0 100% 0 round 24px) -> inset(0) | 380ms cubic-bezier(.4,0,.2,1) | Open card into full screen |
| RSVP bar in | .jlrbar | translateY(40px) scale(.96), opacity 0 -> none | 500ms cubic-bezier(.2,1.2,.4,1) delay 150ms | Event page load (free Link) |
| RSVP choice | .jlrsvp.on | scale .9 -> 1.06 -> 1; emoji scale .4 rotate(-20) -> 1.45 rotate(10) -> 1 | pick 450ms cubic-bezier(.2,1.5,.4,1); emoji 600ms cubic-bezier(.2,1.6,.4,1); bg/color 250ms | Tap Going/Maybe/Can't go |
| Buttons press | .btn, .rsvpb, .jlrsvp | scale(.92-.97) on :active | 150ms (btn cubic-bezier(.3,1.4,.6,1)); jlrsvp 180ms | Press |
| Error shake | .jlshake | translateX +/-5px with slight rotate | 380ms cubic-bezier(.36,.07,.19,.97) | Invalid input (e.g. wrong code) |
| Bobbing emoji | .jlrow emoji | translateY(-4px) rotate(-6deg) loop | 2.4s ease-in-out infinite | Empty states/badges |
| Live dot | .livedot / .jllive | green ring pulse rgba(62,224,127,.6) 0 -> 7px | 1.6-1.8s infinite | "Active now" chips |
| Record dot | red dot #E0344B | opacity 1 -> .25 -> 1 | 1.1s infinite | Recording |
| Toggle switch | switch | background .15s; knob left .15s | 150ms | Toggle settings |
| Progress bars (setup/steps) | fill #A5391C | width | 300ms | Step complete |
| Confirmation card (You're in / booked) | .jlcf | backdrop in 220ms ease-out; card translateY(14px) scale(.92) -> none 450ms cubic-bezier(.2,1.3,.4,1); mark pop scale 0 rotate(-20) 500ms delay 120ms; ring scale 1 -> 1.9 fade 1.1s delay 250ms | see properties | RSVP / booking confirmation |
| Intro text up | .jlin-t/.jlin-s | opacity 0, translateY(12px) -> none | 400ms delay 550ms | Intro screens |
| + action menu | #pm | scrim blur 0 -> blur, all .28s ease; tiles opacity .3s + transform translateY(18px) scale(.97) -> none .42s cubic-bezier(.2,1.3,.4,1); + rotates (transform .35s same curve) | see properties | Tap + |
