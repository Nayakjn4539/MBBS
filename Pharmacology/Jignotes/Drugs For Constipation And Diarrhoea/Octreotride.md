---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 868
---
# Octreotride

### Octreotide

#### Overview
*   **Nature:** Octreotide is a synthetic somatostatin analogue.
*   **Mechanism in GI Tract:** It exhibits a potent antisecretory action as well as an antimotility action on the gut. 

#### Pharmacokinetics
*   **Half-life:** It possesses a relatively long plasma half-life of approximately 90 minutes.
*   **Route of Administration:** It is not effective orally and must be administered via s.c. injection.

#### Therapeutic Indications

**1. Gastrointestinal & Diarrhoeal Conditions**
*   **Secretory diarrhoea:** It is highly effective in the management of secretory diarrhoea. *(Note: It is **not** indicated for the treatment of infective diarrhoea).*
*   **Tumour-induced Diarrhoea:** It is specifically used to control severe diarrhea associated with [[Neuroendocrine Neoplasms#Carcinoid Syndrome|carcinoid syndrome]] and vasoactive intestinal peptide (VIP) secreting tumours (also known as VIPoma).
*   **Refractory diarrhoea:** It is beneficial for managing difficult-to-treat, refractory diarrhoea in AIDS patients.
*   **[[Portal hypertension]] and Varices:** It is utilized (often as an off-label or unlicensed indication) to manage acute bleeding oesophageal varices and portal hypertension prior to definitive endoscopic treatment.

**2. Endocrine Conditions**
*   **[[Acromegaly]]:** Octreotide is a primary drug of choice for the treatment of acromegaly.
*   **Other Endocrine tumours:** It provides symptomatic control for various hormone-secreting tumours, including glucagonoma, [[insulinoma]], [[Neuroendocrine Neoplasms#Somatostatinoma|somatostatinoma]], and thyrotrope adenoma. *(Note: It has no role in the treatment of glioma).*

> [!warning] Diagram Alert
> flowchart showing the mechanism of action of octreotide suppressing the release of various gastrointestinal hormones and endocrine secretions

#### Summary of Octreotide Uses

| Body System | Key Indications |
| :--- | :--- |
| **Gastrointestinal** | Secretory diarrhoea, Refractory diarrhoea (in [[AIDS]]), Bleeding oesophageal varices, Portal hypertension |
| **Endocrine/Oncology** | Acromegaly, Carcinoid syndrome, VIPoma, Glucagonoma, Insulinoma, Somatostatinoma |

#### Mnemonic to Remember the Uses of Octreotide
Remember the acronym **CAVES**:
*   **C** - Carcinoid syndrome
*   **A** - Acromegaly & AIDS-related refractory diarrhoea
*   **V** - VIPoma & Variceal bleeding (Bleeding oesophageal varices)
*   **E** - Endocrine tumours (Glucagonoma, Insulinoma, Somatostatinoma)
*   **S** - Secretory diarrhoea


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
