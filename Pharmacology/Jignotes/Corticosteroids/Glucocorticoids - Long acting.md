---
status: pending
tags: []
subject: Pharmacology
topic: Corticosteroids
up: 272
---

# Glucocorticoids - Long acting

### Long-Acting Glucocorticoids

Long-acting glucocorticoids are highly potent synthetic corticosteroids characterized by a prolonged biological half-life (36–72 hours) and maximal anti-inflammatory activity with virtually zero mineralocorticoid activity (sodium-retaining potential). The primary prototype drugs in this class are [[Dexamethasone]] and Betamethasone.

#### Mechanism of Action
[[Glucocorticoids]] produce their effects through genomic mechanisms that take hours to days to fully manifest. 
1. **Receptor Binding:** The lipid-soluble steroid penetrates the [[cell membrane]] and binds to specific intracellular cytoplasmic receptors (glucocorticoid receptors).
2. **Nuclear Translocation:** After dimerization, the receptor-hormone complex translocates into the [[nucleus]].
3. **Gene Transcription:** The complex attaches to gene promoter elements on the DNA, acting as a transcription factor to induce or repress mRNA synthesis.
4. **Anti-inflammatory Effect:** The primary anti-inflammatory action is mediated by the suppression of nuclear factor-κB activation, down-regulation of inflammatory cytokines, and blocking of prostaglandin synthetase and other [[Type I Hypersensitivity Reaction#Inflammatory Mediators|inflammatory mediators]].

> [!warning] Diagram Alert
> Mechanism of Action of Glucocorticoids showing cytoplasmic receptor binding, nuclear translocation, and altered gene transcription

#### Key Pharmacological Properties
*   **High Potency:** Dexamethasone is one of the longest acting glucocorticoids and is highly potent compared to short- or intermediate-acting agents like [[hydrocortisone]] or [[prednisolone]].
*   **Lack of Fluid Retention:** Because they lack significant mineralocorticoid activity, they do not cause meaningful sodium and water retention, making them ideal for managing conditions where fluid overload is dangerous (e.g., [[cerebral edema]]).

#### Clinical Indications
Long-acting agents are reserved for specific clinical scenarios where sustained [[immunosuppression]], potent anti-inflammatory action, or lack of fluid retention is required. 

| Therapeutic Indication | Clinical Rationale and Dosage Notes |
| :--- | :--- |
| **Cerebral Edema** | Dexamethasone is the drug of choice for reducing intracranial pressure and edema associated with brain tumors or metastases, often given in frequent lower doses (e.g., 4-6 mg every 6 hours). |
| **Antenatal Steroids** | Given to mothers in premature labor to accelerate [[Acute Respiratory Distress Syndrome\|fetal lung maturity]]. Standard regimens use Dexamethasone (e.g., 6 mg 12-hourly for 4 doses) or Betamethasone. |
| **Cancer Chemotherapy** | Dexamethasone is heavily utilized as part of remission induction in [[multiple myeloma]], acute lymphatic leukaemia, and Hodgkin's lymphoma due to marked lympholytic action. |
| **Antiemetic Therapy** | Dexamethasone (8–20 mg i.v.) effectively augments the antiemetic effect of drugs like [[ondansetron]] or [[metoclopramide]] to prevent chemotherapy-induced nausea and vomiting. |
| **Ocular Inflammation** | Applied topically, via intravitreal injection, or through ophthalmic implants to treat [[anterior uveitis]], macular edema, and post-surgical inflammation. |
| **Diagnostic Testing** | The dexamethasone suppression test is the standard pharmacological test used to diagnose [[Cushing Syndrome\|Cushing's syndrome]]. |

#### Adverse Effects (Toxicity)
Chronic administration of systemic, long-acting glucocorticoids is associated with severe, dose-dependent iatrogenic disorders.
*   **Musculoskeletal:** [[Osteoporosis]] (increased risk of fractures), proximal myopathy, and muscle wasting.
*   **Metabolic/Endocrine:** [[Diabetes mellitus]] / glucose intolerance, weight gain, and suppression of pituitary-adrenal axis.
*   **Gastrointestinal:** Increased risk of peptic ulceration.
*   **Immunological:** Profound immunosuppression leading to increased susceptibility to secondary infections (viral, fungal, and bacterial).
*   **Ophthalmologic:** Posterior subcapsular cataracts and secondary open-angle glaucoma (especially with topical ophthalmic use).
*   **Dermatological/Psychiatric:** Fragile skin, severe skin thinning, and psychosis or mood alterations.

#### Mnemonics

**"Bet on Dex"** 
To remember the two main Long-Acting Glucocorticoids:
*   **Bet** = Betamethasone
*   **Dex** = Dexamethasone

**"CUSHINGOID"**
To remember the adverse effects of chronic corticosteroid therapy:
*   **C**ataracts (Posterior subcapsular cataracts)
*   **U**lcers (Peptic ulceration)
*   **S**triae / Skin thinning (Fragile skin)
*   **H**ypertension / Hirsutism
*   **I**mmunosuppression / Infections
*   **N**ecrosis of the femoral head (avascular)
*   **G**lucose intolerance (Diabetes mellitus)
*   **O**steoporosis / Obesity
*   **I**mpaired wound healing
*   **D**epression / Psychosis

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
