---
status: pending
tags: []
subject: Dermatology
topic: Malignant Dermal Tumors
up: 294
---

# Microcystic Adnexal Carcinoma

### Microcystic Adnexal Carcinoma (MAC)

Also known as sclerosing sweat duct carcinoma, this is a rare, locally aggressive malignant cutaneous neoplasm with adnexal differentiation. It is notorious for its deceptive clinical appearance and its tendency for deep, subclinical spread. 

#### Clinical Features
* Presents typically as a firm, indurated, slow-growing plaque or nodule.
* Most commonly found on the head and neck (especially the central face, such as the upper lip), though it can be found in atypical locations.
* Frequently misdiagnosed clinically because it closely mimics a benign [[Secondary Skin Lesions#Scar|scar]] or other sclerosing tumors like morpheic basal cell carcinoma.

#### Histopathology
The microscopic architecture is biphasic and deeply infiltrative:
* **Superficial Component:** Composed of ducts, keratinous cysts, and small cords of cells. This area superficially resembles a [[syringoma]], often displaying a "paisley tie" pattern of epithelial islands.
* **Deep Component:** Consists of nests and strands of atypical cells deeply infiltrating a dense stroma (sclerotic or desmoplastic stroma).
* **Perineural invasion:** This is a hallmark feature. It is common and can be extensive, tracking along nerve sheaths far beyond the clinically apparent margins. This subclinical spread explains the frequent local recurrence after standard surgical excision.

> [!warning] Diagram Alert
> histological slide showing the superficial keratinous cysts and deep cords of cells in a dense sclerotic stroma, highlighting areas of perineural invasion

#### Differential Diagnosis
Because of its sclerotic nature and "paisley tie" epithelial islands, microcystic adnexal carcinoma must be carefully distinguished from other cutaneous tumors. Immunohistochemical markers are often proposed to aid in distinguishing MAC from its mimics.

| Tumor Type | Key Distinguishing Features from MAC |
| :--- | :--- |
| **Morpheic basal cell carcinoma / Infiltrative basal cell carcinoma** | Shows strands of basaloid cells in a dense stroma but lacks the dual (ductal and keratinous cystic) differentiation of MAC. |
| **Desmoplastic trichoepithelioma** | A benign adnexal tumor; it lacks deep infiltrative growth into the subcutis and muscle, and it lacks extensive perineural invasion. |
| **Syringoma** | A benign tumor that shares the superficial "paisley tie" ductal appearance but lacks the deep, deeply infiltrative, and atypical stromal components. It does not exhibit perineural invasion. |
| **[[Desmoplastic melanoma]]** | Melanocytic origin; distinguishable via distinct [[immunohistochemistry]] (e.g., S-100, SOX-10 positive). |
| **[[Squamous cell carcinoma]] (SCC)** | May be sclerosing/desmoplastic but lacks the typical microcystic and ductal architecture. |
| **Scar** | Lacks neoplastic epithelial cords and cysts completely. |

#### Management and Treatment
* **[[Mohs micrographic surgery]]**: This is the definitive treatment of choice. Because MAC exhibits extensive subclinical spread via perineural invasion, Mohs surgery provides the highest cure rate by ensuring 100% margin control.
* **[[Radiation therapy]]**: Its use in MAC is highly controversial.
  * *Monotherapy:* Considered inadequate. Using radiation alone has the potential to lead to recurrence and may induce more aggressive tumor behavior.
  * *Adjunctive use:* It may be useful as adjuvant radiotherapy in select high-risk cases or when surgical margins are impossible to clear.

#### Mnemonic for MAC Features
**M.A.C.**
* **M**icrocysts and ducts superficially (looks like syringoma)
* **A**ggressive deep infiltration in a dense stroma
* **C**ommon perineural invasion requiring Mohs micrographic surgery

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
