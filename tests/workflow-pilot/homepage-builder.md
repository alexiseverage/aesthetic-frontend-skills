# Moth Watch Page Kit

The club member’s task is to arrange a page for a fictional moth observing group, preview what it says and keep a copy. The original prototype implements a layout choice, an in-tab draft, a local preview and a separate review before local download. [Task brief](briefs/homepage-builder.txt) · [Interactive fixture](homepage-builder/index.html)

## Installed guidance and neighbors

The earlier installed guidance could suggest a design with gray desktop chrome, an HTML tab, a palette and a guestbook. That would emphasize recognition through surface details. The current guide emphasizes the authoring task. The layout controls and draft use the same green surface, the active stage stays visible, and the local preview uses different typography and colors. The page remains identifiable through review and download. A single template selector and two fields are enough for this task. [Earlier installed entry](https://github.com/alexiseverage/aesthetic-frontend-skills/blob/5be22c30c3ad4587174b5c0bd388a52b2a5424da/skills/aesthetic-literacy/aesthetics/personal-homepage-builder.md) · [Current installed entry](../../skills/aesthetic-literacy/aesthetics/personal-homepage-builder.md)

On the same brief, **Early Internet / Web 1.0** would present the group's already written index as a visitor document with named topics and keeper-authored links. **MySpace Chaos** would give members a public profile whose bespoke modules carry recurring platform actions, such as contact and comments. The design comparison is analytical. The implemented tool has a different job. A member chooses what the page will contain, checks the reader view and explicitly decides whether to export it. [Early Internet study](../../knowledge/aesthetics/early-internet.md) · [MySpace Chaos study](../../knowledge/aesthetics/myspace-chaos.md)

The FrontPage Express selection view informs the short list of setup choices. FrontPage 2000's file menu informs the separation between checking content and committing it. Composer's editor and browser screenshots show the content through two different shells. The fixture's olive palette, typography, outlines, focus placement and local export are proposed design decisions. All transitions settle immediately. [Dated source views and claim limits](../../knowledge/aesthetics/personal-homepage-builder.md#work-and-claim-record-v1)

## Browser verification

The probe starts at the layout choice, selects the Night watch radio with an arrow key and types a long title and note. It then checks the preview, returns to the draft and confirms both fields survive. Focus returns to Open local preview. Canceling export returns to Review export. Confirming the separate export produces one standalone HTML file with escaped content, the selected layout colors and no editor controls. The probe captures no HTTP requests and reopens the HTML with scripts disabled and the browser offline. It also checks identical behavior at 320 CSS pixels with 200% text and reduced motion. The long title wraps without horizontal overflow. This is a same-author task verification. Screen-reader and independent side-by-side agent reviews remain open.

The preview renders are original application material and contribute zero historical works. [1120px preview](homepage-builder/preview-wide.png) · [320px, 200% text preview](homepage-builder/preview-narrow.png)

With Playwright available on Node’s module path, set `CHROME_BIN` to a local Chrome executable and run `node tests/workflow-pilot/check-homepage-builder.cjs`. The optional argument is an existing capture directory. [Playwright probe](check-homepage-builder.cjs)
