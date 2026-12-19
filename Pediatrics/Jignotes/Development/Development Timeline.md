---
status: pending
tags: []
subject: Pediatrics
topic: Development
up: 17.9
Date: 2026-04-24
Time: 11:10
video link:
---
# Table
| Age | Gross Motor Development | Fine Motor Development | Language Milestones | Social/Behavioural Milestones |
|---|---|---|---|---|
| **2 months** | The infant exhibits minimal head lag when pulled into a sitting position and can lift the face to 45 degrees in the prone position. | Fists are mostly open, and the primitive grasp reflex is slight or absent. | The infant vocalizes when talked to. | The infant exhibits a social smile after being talked to. |
| **3 months** | The infant has partial head control, bears weight on the forearms in a prone position, and achieves complete neck holding. | The infant follows objects, exhibits coordinated hand and eye movements, and shows hand regard. | The infant turns their head toward a sound and makes cooing (musical vowel) sounds. | The infant recognizes their mother and anticipates feeds. |
| **4 months** | The infant can roll over, and head lag is minimum with a less rounded back. | The infant exhibits a bidextrous reach or grasp and brings hands together in the midline. | The infant laughs loud. | The infant fixates attention on objects. |
| **6 months** | The infant sits with support (tripod posture) and bears almost entire weight when made to stand. | The infant uses a unidextrous reach, shows an ulnar or immature palmar grasp, and transfers objects. | The infant uses monosyllables (ba, da, pa), ah-goo sounds, and babbling. | The infant recognizes strangers (stranger anxiety), enjoys mirrors, and plays peek-a-boo. |
| **9 months** | The infant sits without support, pulls to stand, crawls, and pivots. | The infant uses an immature pincer grasp, probes with the forefinger, and looks for dropped cubes indicating object permanence. | The infant uses bisyllables (mama, baba, dada) and responds to their name. | The infant waves "bye-bye" and plays "peek a boo". |
| **1 year** | The child stands independently, walks with support or one hand held, and creeps well. | The child uses a mature pincer grasp and mature radial grasp, and throws objects. | The child uses 1-2 meaningful words. | The child plays a simple ball game, comes when called, and points to desired objects. |
| **15 months** | The child walks alone without support, creeps upstairs, and climbs furniture. | The child makes a tower of 2 blocks, imitates scribbling, drinks from a cup without spilling, and turns 2-3 pages of a book at a time. | The child uses jargon and speaks 2-3 meaningful words. | The child indicates wet pants and points to objects in which they are interested. |
| **18 months** | The child runs, walks backwards, and walks up steps one foot at a time. | The child scribbles and draws vertical lines, makes a tower of 3-4 blocks, feeds himself with a spoon, and unscrews lids. | The child has a vocabulary of 3-5 to 8-10 meaningful words and follows simple commands. | The child copies parents in domestic tasks like sweeping (domestic mimicry) and points to body parts. |
| **2 years** | The child walks up and downstairs with both feet on one step, jumps, and kicks a ball. | The child makes a tower of 6 blocks, draws horizontal and circular strokes, and turns door knobs. | The child speaks 25-50 to 100 words, uses 2-3 word sentences, and uses pronouns like "I", "me", and "you". | The child asks for food, drink, or the toilet, engages in parallel play, pulls people to show toys, and is dry by night. |
| **3 years** | The child rides a tricycle, stands on one foot, and goes upstairs with alternate feet. | The child makes a tower of 8-9 blocks, copies a circle, imitates a bridge, and threads beads. | The child asks questions, has a vocabulary of 250 words, and knows their full name and gender. | The child shares toys, engages in group play, knows their full name and gender, and undresses self. |
| **4 years** | The child hops on one foot and goes downstairs with alternate feet. | The child copies a cross, draws a man with a head, legs, and trunk, and builds a bridge with blocks. | The child tells stories and rhymes, names 4 colors, and counts correctly. | The child plays cooperatively in a group and goes to the toilet alone. |
| **5 years** | The child skips, hops, and can climb alternate steps. | The child copies a triangle, builds a gate with blocks, and draws a detailed man. | The child asks the meanings of words and speaks in at least 10-word sentences. | The child helps in household tasks, dresses and undresses, and comforts others. |

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
