---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 782
---

# Lower Female Genital Tract - Gardnerella Vaginalis

### Gardnerella vaginalis

**Gardnerella vaginalis** is a gram-negative rod and a very frequent cause of **bacterial vaginitis** in the lower female genital tract. It is an important bacterial pathogen that can be readily detected during the examination of a routine **Pap smear**.

#### Cytopathological Features (Pap Smear Findings)
The cytological diagnosis of this infection relies on identifying specific morphological alterations in the exfoliated cells and the background flora:

*   **Organism Morphology:** The pathogen manifests as tiny, blue-stained *cocco-bacillary organisms*.
*   **clue cells:** The bacteria characteristically adhere to and cover the affected **squamous cells**, imparting a distinct *grainy appearance* to their cytoplasm and obscuring the cell margins. These bacteria-laden epithelial cells are the diagnostic hallmark of the infection and are termed **clue cells**.
*   **Smear Background:** The background of the smear is typically "clean" but is notably devoid of the normal, healthy vaginal flora known as **Döderlein bacilli** (lactobacilli).

> [!warning] Diagram Alert
> microscopic view of a pap smear demonstrating clue cells which are squamous epithelial cells covered by granular blue coccobacilli against a clean background lacking doderlein bacilli

#### Normal vs. Infected Smear Characteristics 

| Feature | Normal Vaginal Smear | **Gardnerella vaginalis** Infection |
| :--- | :--- | :--- |
| **Epithelium** | Clear **squamous cells** with sharp borders | **squamous cells** covered by bacteria (**clue cells**) having a grainy appearance |
| **Microbial Flora** | Abundant **Döderlein bacilli** | Abundant blue-stained cocco-bacillary organisms |
| **Background** | Clean | Clean but completely devoid of **Döderlein bacilli** |

#### Mnemonic
To easily recall the cytological presentation of *Gardnerella*, remember the **ABC**s:
*   **A**bsent **Döderlein bacilli**
*   **B**lue-stained cocco-bacillary organisms
*   **C**lue cells (grainy **squamous cells**)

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
