---
status: pending
tags: []
subject: Dermatology
topic: Vasculitis
up: 176
---

# Giant Cell Arteritis

### Giant Cell Arteritis ([[Giant Cell Arteritis|Temporal Arteritis]])

Giant cell arteritis (GCA), also known as temporal arteritis, cranial arteritis, and Horton's disease, is a systemic vasculitis primarily affecting large and medium-sized arteries, most notably the branches of the carotid artery. 

#### Epidemiology & Demographics
*   **Age:** Predominantly a disease of individuals over 50 years of age, with a mean age of onset greater than 70 years.
*   **Gender:** Favors women over men with a 2:1 ratio.
*   **Ethnicity:** It is most common in white populations and remains uncommon in African Americans.

#### Pathophysiology
*   Characterized by a necrotizing arteritis consisting of granulomas and giant cells.
*   The presence of tumor necrosis factor (TNF) polymorphisms in patients suggests a strong genetic predisposition linking both GCA and polymyalgia rheumatica.
*   Inflammation leads to vessel occlusion, resulting in ischemic complications in the supplied tissues.

#### Clinical Features
**Local / Ischemic Symptoms:**
*   **Headache:** Unilateral, constant, severe, and boring headache.
*   **Scalp Changes:** Exquisite tenderness in the scalp overlying the temporal artery or occipital artery.
*   **Orofacial Pain:** Ear and parotid pain, as well as mastication-induced jaw claudication.

**Ocular Symptoms:**
*   [[Blindness]] is the most feared and severe complication.
*   Visual loss is often preceded by premonitory symptoms, making early diagnosis critical.
*   Accounts for approximately 10% of [[central retinal artery occlusion]] cases.

**Systemic Symptoms:**
*   [[Fever]] and [[Definition and Classification of Anemia|anemia]].
*   **Polymyalgia rheumatica (PMR):** Seen in 50% of patients. Presents as proximal, symmetric, and severe morning or day-long limb girdle stiffness, soreness, and pain. 

**Extracranial/Large-Vessel Involvement:**
*   GCA may involve the aorta and its proximal branches (mimicking [[Takayasu arteritis]]).
*   Places patients at high risk for aortic [[aneurysm]] and [[aortic dissection]].

> [!warning] Diagram Alert
> Illustration comparing the histological cross-section of a normal temporal artery versus one with giant cell arteritis, highlighting granulomatous inflammation, giant cells, and luminal narrowing.

#### Diagnosis
Prompt diagnosis is essential to avoid irreversible complications, but treatment should not be delayed for diagnostic testing.

*   **Laboratory Findings:** 
    *   An elevated ESR (ESR) greater than 50 mm/h is present in >90% of patients.
*   **Temporal Artery Biopsy:** 
    *   Considered the gold standard and generally diagnostic.
    *   Requires at least a 2-cm segment due to the presence of "skip lesions" (focal inflammation).
    *   Even arteries that appear completely normal on physical palpation can yield diagnostic histopathological findings.
*   **Imaging Modalities:**
    *   Magnetic resonance angiography, color Doppler ultrasonography, and duplex ultrasonography are noninvasive diagnostic methods.
    *   Useful for confirming clinical suspicion, identifying the optimal biopsy site, or occasionally obviating the need for a biopsy altogether.

| Differential Diagnosis to Consider |
| :--- |
| Temporal arteritis can be a localized clinical manifestation of other systemic vasculitides, meaning not all inflamed temporal arteries equal primary GCA. |
| [[Polyarteritis nodosa]] (PAN) |
| [[Granulomatosis with polyangiitis]] (GPA / Wegener's) |
| [[Microscopic polyangiitis]] (MPA) |

#### Management
*   **Immediate Corticosteroids:** Systemic therapy must be initiated immediately upon clinical suspicion. **Never postpone therapy waiting for a biopsy**. 
*   **Time-Sensitivity:** If visual symptoms are present, treatment must begin within the first 48 hours of onset to prevent permanent blindness.

#### 🧠 Mnemonic for Giant Cell Arteritis
**CRANIAL**
*   **C**laudication (Jaw pain on chewing)
*   **R**heumatica (Polymyalgia rheumatica association)
*   **A**rteritis (Temporal/cranial arteries)
*   **N**o vision (Blindness risk / Central retinal artery occlusion)
*   **I**nflammation (Erythrocyte sedimentation rate > 50)
*   **A**ged > 50 years
*   **L**arge/medium vessel vasculitis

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
