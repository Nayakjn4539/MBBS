---
status: pending
tags: []
subject: Pathology
topic: Blood Vessels
up: 370
---

# Polyarteritis Nodosa

### Polyarteritis Nodosa (PAN)

**Polyarteritis Nodosa (PAN)** is a systemic necrotizing vasculitis that typically affects small-sized muscular arteries and medium-sized muscular arteries across multiple organs. A highly distinguishing characteristic of PAN is that it classically **spares the pulmonary circulation**.

#### Etiopathogenesis
*   **Mechanism**: The disease is primarily driven by a [[Type III hypersensitivity reaction]] resulting from immune complex deposition in the vessel walls. 
*   **Associated Infections**: Roughly 30% of cases are strongly associated with chronic Hepatitis B virus infection, with the [[Viral Hepatitis B and C\|Hepatitis B surface antigen]] ([[Hepatitis B|HBsAg]]) and anti-HBsAg antibody complexes depositing in the affected vessels.
*   **Demographics**: Most commonly affects young adults, with a slightly higher prevalence in males. 
*   **Vessel Preference**: Displays a predilection for vessel bifurcations and branch points.

#### Clinical Features
The clinical presentation depends on the specific vascular bed involved, as impaired perfusion leads to distal ischemia, [[infarction]], and hemorrhage.

*   **Constitutional Symptoms**: Non-specific systemic features including fever (a classic cause of Pyrexia of Unknown Origin), malaise, fatigue, myalgias, arthralgias, and weight loss.
*   **Renal Involvement** (Most common): Causes [[Systemic hypertension|hypertension]] (due to decreased renal perfusion activating the renin-angiotensin system), hematuria, and [[Acute renal failure\|renal failure]]. 
*   **Gastrointestinal Tract**: Involvement of the mesenteric artery leads to severe abdominal pain (especially after meals) and melena.
*   **Neurologic**: Presents as mononeuritis multiplex (e.g., wrist drop or foot drop), cranial nerve palsies, and optic neuritis.
*   **Skin**: Painful subcutaneous nodules, ulcers, and livedo reticularis. 
*   **Ocular**: Watery eyes and [[episcleritis]].

***Mnemonic for PAN clinical features: PAN SPares***
*   **P** - **P**ulmonary system is spared
*   **A** - **A**bdominal pain (mesenteric ischemia) / **A**neurysms 
*   **N** - **N**europathy (mononeuritis multiplex)
*   **S** - **S**tring-of-pearls appearance on imaging
*   **P** - **P**ositive for Hepatitis B (in 30%)

#### Gross Pathology & Imaging
*   **Macroscopic appearance**: Small, beaded nodular swellings develop along the segments of the involved arteries. 
*   **Aneurysm Formation**: The focal necrotizing inflammation severely weakens the arterial wall, leading to multiple microaneurysms, which are prone to rupture. 
*   **Imaging**: Angiography classically reveals a **string-of-pearls appearance**. This is caused by alternating areas of aneurysmal dilatation (the "pearls") and regions of fibrotic narrowing or spasm (the "string").

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Polyarteritis Nodosa, starting from immune complex deposition to transmural inflammation, leading to alternating aneurysm formation and fibrotic healing (string-of-pearls)

#### Microscopic Features
The histopathological hallmark of Polyarteritis Nodosa is that **lesions of varying stages can be present simultaneously** in different vessels or even within the same vessel. The lesions are usually segmental (involving only part of the circumference). 

| Stage of Lesion | Microscopic Findings |
| :--- | :--- |
| **Acute Stage** | Characterized by transmural inflammation with striking **fibrinoid necrosis** (bright eosinophilic, hyaline-like material) of the inner half of the vessel wall. Inflammatory infiltrate is rich in [[Leukocyte Classification#Neutrophils\|neutrophils]], [[Neutrophil Structure and Function\|eosinophils]], and mononuclear cells (periarteritis). Superimposed [[thrombosis]] may occlude the lumen. |
| **Healing Stage** | Features marked fibroblastic proliferation and influx of [[macrophages]] replacing the acute inflammatory cells. The internal elastic lamina is fragmented. |
| **Healed Stage** | Characterized by dense fibrocollagenous tissue replacing the necrotic media. This leads to marked fibrous intimal thickening and luminal narrowing, resulting in chronic ischemia of downstream organs. |

#### Diagnosis and Treatment
*   **Laboratory Findings**: Markedly raised ESR (ESR), leukocytosis, [[Pulmonary Eosinophilia|eosinophilia]], and elevated serum alkaline phosphatase. **Note:** Unlike many other small-vessel vasculitides, PAN is typically **ANCA-negative**.
*   **Biopsy**: Histological confirmation requires a biopsy of an involved artery (e.g., sural nerve biopsy, skin, or muscle). 
*   **Management**: Without treatment, the disease is uniformly fatal. The mainstay of therapy involves immunosuppression with [[Topical and Systemic Corticosteroids|corticosteroids]] and [[cyclophosphamide]]. Antiviral therapy is crucial for Hepatitis B-positive patients.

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
