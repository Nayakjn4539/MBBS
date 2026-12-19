---
status: pending
tags: []
subject: Anatomy
topic: Thoracic Blood Supply
up: 481
---
# Anterior Intercostal Arteries

The anterior intercostal arteries are essential components of the thoracic blood supply, delivering oxygenated blood to the anterior structures of the [[thoracic wall]]. Because only the first ten ribs reach the front of the body, there are only nine intercostal spaces located anteriorly.

A unique characteristic of the anterior thoracic blood supply is that **two** anterior intercostal arteries are present within each of these nine spaces.

#### Origins and Distribution

The origin of these arteries varies depending on the specific intercostal space they supply:

- **Spaces 1 through 6:** The two anterior intercostal arteries in the upper six spaces arise directly from the [[internal thoracic artery]].
- **Spaces 7 through 9:** The two arteries in the seventh, eighth, and ninth spaces branch off from the [[musculophrenic artery]] (which is a terminal branch of the internal thoracic artery).
- **Spaces 10 and 11:** There are no anterior intercostal arteries in the 10th and 11th spaces, as these spaces do not have an anterior boundary.

#### Anatomical Course and Anastomoses

- The anterior intercostal arteries travel laterally from the margin of the [[sternum]] within the intercostal spaces.
- They terminate at the level of the costochondral junction.
- At their termination, they form vital anastomotic networks by directly connecting with the corresponding [[posterior intercostal arteries]] and their collateral branches.

#### Areas of Supply

These vessels are responsible for the perfusion of multiple superficial and deep structures in the anterior chest region:

- **Muscles:** They supply the anterior portions of the intercostal muscles and the overlying pectoral muscles.
- **Pleura:** They supply the underlying parietal pleura.
- **Breast Tissue:** Specialized mammary branches arise from the anterior intercostal arteries in the second, third, and fourth intercostal spaces. These branches supply the mammary gland and the covering skin. Notably, these vessels undergo significant enlargement during lactation.

| Intercostal Space       | Originating Artery           | Number of Arteries per Space |
| :---------------------- | :--------------------------- | :--------------------------- |
| **1st to 6th Spaces**   | Internal thoracic artery | Two                          |
| **7th to 9th Spaces**   | Musculophrenic artery    | Two                          |
| **10th to 11th Spaces** | None (Absent anteriorly)     | Zero                         |

> [!warning] Diagram Alert
> Anterior thoracic wall showing the internal thoracic artery descending parallel to the sternum, branching into two anterior intercostal arteries per space for spaces 1-6, and terminating into the musculophrenic and superior epigastric arteries, with the musculophrenic artery supplying spaces 7-9

#### Mnemonic

To easily remember the origins of the anterior intercostal arteries based on their spaces:
**"I AM covering the front!"**

- **I** = Internal thoracic artery (Spaces 1-6)
- **A** = Anterior intercostal arteries
- **M** = Musculophrenic artery (Spaces 7-9)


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
