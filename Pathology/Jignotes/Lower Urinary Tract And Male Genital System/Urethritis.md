---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 748
---

# Urethritis

**Definition**
Urethritis is the acute or chronic inflammatory involvement of the [[urethra]]. It most commonly arises as an ascending infection and is a prominent category of lower urinary tract infection. 

**Etiologic Agents**
The inflammation is primarily caused by sexually transmitted pathogens. The two most common organisms are:
*   *[[Chlamydia trachomatis]]* (leading cause of non-gonococcal urethritis)
*   *[[Neisseria gonorrhoeae]]* (leading cause of gonococcal urethritis)

> **Mnemonic:** 
> Patients with urethritis complain that they "**C**an't **G**o" (due to painful urination):
> **C** = *Chlamydia trachomatis*
> **G** = *Gonococcus* (*Neisseria gonorrhoeae*)

**Clinical Features**
*   **Dysuria**: This is the most dominant presenting sign in patients with urethritis. 
*   **Mucopurulent discharge**: Patients typically present with a thick, yellowish-green exudate from the urethral meatus.

> [!warning] Diagram Alert
> flowchart showing the ascending infection pathway of pathogens leading to urethral inflammation and clinical presentation

**Pathology and Morphology**
The gross and microscopic pathologic changes in urethritis are similar to inflammation found elsewhere in the lower urinary tract. 
*   **Acute Inflammation:** The primary infection is characterized by a dense acute inflammatory exudate with a massive predominance of [[Leukocyte Classification#Neutrophils|neutrophils]]. 
*   **Morphologic Similarity:** The mucosal tissue response in *Chlamydia trachomatis* urethritis is virtually identical to the tissue response seen in [[gonorrhea]], making them indistinguishable on routine morphology alone. 

**Laboratory Findings**
A classic and highly tested diagnostic clue for urethritis is the presence of **sterile pyuria**.

| Laboratory Test | Typical Findings in Urethritis |
| :--- | :--- |
| **Urinalysis** | Cloudy urine, positive leukocyte esterase, and marked pyuria (greater than 10 [[Functions of Blood\|white blood cells]] per high power field). |
| **Urine Culture** | Routine bacterial cultures are negative (hence the term "sterile" pyuria), pointing towards fastidious intracellular organisms. |
| **Gram Stain** | Organisms like *Chlamydia trachomatis* are typically **not visible** in Gram-stained smears or tissue sections. |

**Complications**
*   **Urethral stricture**: Severe or untreated inflammation can lead to scarring and narrowing of the urethral lumen. Notably, strictures are much more strongly associated with a classic gonococcal infection and are less commonly seen following non-gonococcal urethritis.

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
