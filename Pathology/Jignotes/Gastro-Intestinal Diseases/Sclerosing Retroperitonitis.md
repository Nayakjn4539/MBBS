---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 624
---

# Sclerosing Retroperitonitis

*Please note: The provided sources only briefly classify idiopathic retroperitoneal fibrosis as a tumour-like lesion of the retroperitoneum. To provide a comprehensive and exam-ready response, the detailed notes below incorporate external medical knowledge that is not from the provided sources. You may want to independently verify this supplementary information.*

### Sclerosing Retroperitonitis (Idiopathic Retroperitoneal Fibrosis)

Sclerosing retroperitonitis, also widely known as idiopathic retroperitoneal fibrosis or Ormond disease, is a rare disorder characterized by the development of extensive fibroinflammatory tissue in the retroperitoneal space. It is primarily classified as a tumour-like lesion of the retroperitoneum. The progressive [[fibrosis]] typically encases and obstructs vital retroperitoneal structures, most notably the [[ureters]] and great blood vessels. 

#### Aetiology and Classification
The condition is broadly divided into primary (idiopathic) and secondary forms.

**1. Primary (Idiopathic) Retroperitoneal Fibrosis**
*   Accounts for approximately 70-80% of all cases.
*   It is now widely considered to be a localized manifestation of IgG4-related disease (IgG4-RD), a systemic fibroinflammatory condition characterized by tissue infiltration with IgG4-positive plasma cells.
*   Believed to have an autoimmune basis, potentially triggered by an allergic reaction to insoluble lipid ceroid leaking from atherosclerotic plaques in the abdominal aorta.

**2. Secondary Retroperitoneal Fibrosis**
Occurs secondary to known triggers or underlying pathologies. 

> **Mnemonic for Secondary Causes: DIRT**
> *   **D**rugs (e.g., methysergide, beta-blockers, ergotamine derivatives)
> *   **I**nfections / Inflammatory (e.g., [[tuberculosis]], [[histoplasmosis]], [[actinomycosis]])
> *   **R**adiation therapy
> *   **T**umours / Trauma (e.g., [[lymphoma]], carcinoid tumour, prior retroperitoneal surgery, or retroperitoneal haemorrhage)

| Feature | Primary (Idiopathic) | Secondary |
| :--- | :--- | :--- |
| **Frequency** | >70% of cases | <30% of cases |
| **Pathogenesis** | Autoimmune / IgG4-related disease | Reactive fibrosis due to drugs, infection, or malignancy |
| **Associated Lesions** | Aortitis, Riedel thyroiditis, autoimmune pancreatitis | Specific to the underlying trigger (e.g., neoplasm) |
| **Treatment Response** | High responsiveness to [[Topical and Systemic Corticosteroids\|corticosteroids]] | Relies on treating the underlying cause / stopping the offending drug |

#### Morphology
**Gross Pathology**
*   Presents as a firm, woody, pale-grey to white fibrotic plaque or mass.
*   Typically centered over the lower lumbar spine and sacral promontory.
*   The mass extends laterally and superiorly, frequently enveloping and compressing the ureters, inferior vena cava, and abdominal aorta. 

**Microscopic Pathology**
*   **Early Phase:** Displays active inflammation with a dense inflammatory infiltrate composed primarily of [[lymphocytes]], [[macrophages]], and abundant plasma cells, set within a background of loose connective tissue.
*   **IgG4-RD Features:** When part of the IgG4-RD spectrum, the tissue exhibits characteristic storiform fibrosis (a cartwheel pattern of collagen), obliterative phlebitis (inflammation of venous walls), and a high tissue concentration of IgG4-positive plasma cells.
*   **Late Phase:** The cellularity diminishes, leaving behind dense, acellular, and highly cross-linked collagenous fibrous tissue.

> [!warning] Diagram Alert
> flowchart illustrating the pathogenesis and complications of sclerosing retroperitonitis, showing the progression from retroperitoneal inflammation and fibrosis to the encasement of ureters, leading to bilateral hydronephrosis and subsequent post-renal acute kidney injury

#### Clinical Features
The clinical presentation is largely a consequence of the mechanical compression of retroperitoneal structures:
*   **Pain:** The most common early symptom. Dull, insidious, poorly localized flank pain, back pain, or [[Chronic abdominal pain|abdominal pain]].
*   **Ureteral Compression:** Leads to unilateral or bilateral hydronephrosis, which can manifest as oliguria, anuria, and eventual post-renal [[Acute renal failure|renal failure]].
*   **Vascular Compression:** Compression of the inferior vena cava or iliac veins can cause lower extremity oedema and predispose the patient to [[deep vein thrombosis]].
*   **Systemic Symptoms:** Low-grade fever, weight loss, fatigue, and elevated acute phase reactants (such as ESR and [[C-Reactive Protein#C-Reactive Protein|C-reactive protein]]).

#### Complications
*   [[Obstructive uropathy]] leading to chronic renal failure.
*   Venous claudication and thromboembolism.
*   Bowel obstruction (rarely, if the fibrotic process extends anteriorly to involve the mesentery).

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
