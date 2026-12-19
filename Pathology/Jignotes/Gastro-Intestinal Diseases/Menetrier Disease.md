---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 580
---

# Menetrier Disease

**Definition and Pathogenesis**
* Menetrier disease is a rare, acquired form of hypertrophic gastropathy.
* **Pathogenesis:** The structural derangements and mucosal overgrowth are directly attributed to the increased production of TGF-alfa (Transforming growth factor-alpha).

**Morphology**
> [!warning] Diagram Alert
> Gross appearance of the stomach showing massive cerebriform enlargement of the rugal folds
* **Gross Features:** The hallmark of the disease is a massive, **cerebriform enlargement** (or hypertrophy) of the rugal folds. The disease predominantly involves the body and the fundus of the stomach.
* **Microscopic Features:** 
  * Characterized by marked epithelial hyperplasia which primarily affects the foveolar mucous cells. 
  * The underlying gastric glands often become **dilated** and **tortuous**.

**Clinical Features**
* **Age of Onset:** It typically affects patients in the age group of **30–60 years**.
* **Classic Presentation:**
  * **Hypoproteinaemia:** Occurs secondary to a severe protein-losing enteropathy from the hyperplastic gastric mucosa.
  * **Weight loss**.
  * **[[Diarrhoea]]**.

**Treatment**
* The management of Menetrier disease is predominantly **supportive only**.
* Therapy primarily centers around correcting the severe nutritional deficits through parenteral nutritional supplementation.

> **Mnemonic to remember Menetrier Disease:** **MEN**
> * **M**ucous cell hyperplasia / **M**assive rugal folds
> * **E**nlarged due to elevated TGF-alfa
> * **N**o protein / **N**utritional loss (Hypoproteinaemia & weight loss)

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
