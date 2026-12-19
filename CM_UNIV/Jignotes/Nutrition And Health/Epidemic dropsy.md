---
status: pending
tags: []
subject: Community medicine
topic: Nutrition And Health
up: 399
---

### **Epidemic Dropsy**

**Epidemic Dropsy** is a toxic, non-communicable condition caused by the consumption of food adulterated with a specific plant toxin. It presents primarily with cardiovascular and ocular complications and has historically caused significant morbidity and mortality in India.

> [!warning] Diagram Alert
> Flowchart showing the pathogenesis of Epidemic Dropsy: from ingestion of adulterated mustard oil -> Sanguinarine absorption -> Inhibition of pyruvic acid oxidation -> Accumulation of pyruvic acid -> Capillary dilatation and increased permeability -> Albumin loss -> Bilateral pedal edema

#### **1. Epidemiological Determinants**
*   **Toxic Agent:** <u>Sanguinarine</u>, a toxic alkaloid.
*   **Source/Vehicle:** Mustard oil accidentally or deliberately adulterated with the seeds or oil of ***Argemone mexicana*** (commonly known as prickly poppy). 
*   **Identification of Source:** Argemone seeds closely resemble mustard seeds. The extracted argemone oil is orange in color and possesses a distinctively acrid odor.
*   **Natural Host / Affected Population:** It affects individuals of all ages **except** exclusively breast-fed infants, as they do not consume the contaminated cooking oil.
*   **Transmission:** Strict ingestion (food-borne) through contaminated mustard oil.
*   **Risk of Human-to-Human Transmission:** **None**. It is a purely toxicological condition, not an infectious disease.

#### **2. Pathogenesis & Clinical Picture**
The toxin *sanguinarine* interferes with the oxidation of pyruvic acid, causing it to accumulate heavily in the blood. This leads to capillary dilatation, increased permeability, and severe proteinuria (specifically, the loss of albumin), which culminates in widespread edema. 

**Key Clinical Features:**
*   **Sudden, non-inflammatory, bilateral pedal swelling** (edema of the legs).
*   Gastrointestinal distress, particularly **diarrhea**.
*   Respiratory distress (**dyspnea**) and **cardiac failure**.
*   **Glaucoma** (raised intraocular pressure), which is a unique and dangerous complication.
*   **"Sarcoids"**: Dilatation of skin capillaries resulting in localized vascular lesions.
*   *Mortality Rate:* Varies significantly from **5% to 50%**, usually due to cardiac failure.

> **Mnemonic for Clinical Features of Epidemic Dropsy:**
> **"SAD C.G."** (Think of a *sad cardiac guy* with swollen legs)
> *   **S**udden bilateral swelling of legs (non-inflammatory)
> *   **A**lbuminuria (proteinuria)
> *   **D**iarrhea / **D**yspnea
> *   **C**ardiac failure
> *   **G**laucoma

#### **3. Diagnosis / Detection in Mustard Oil**
Diagnosis is primarily epidemiological and clinical, supported by the chemical analysis of the suspected mustard oil.

| **Test Name** | **Mechanism & Result** | **Sensitivity / Remarks** |
| :--- | :--- | :--- |
| **Nitric Acid Test** | Add nitric acid to the oil and shake. Positive result yields a **brown to orange-red color**. | Detects argemone oil concentrations up to **0.25%**. |
| **Paper Chromatography Test** | Chromatographic separation of alkaloids. | **Most sensitive test.** Detects trace amounts up to **0.0001%**. |
| **Ferric Chloride Test** | Chemical reaction detecting alkaloid presence. | Used as a supplementary chemical test. |

#### **4. Treatment and Management**
*   **Immediate Withdrawal:** Stop the consumption of the contaminated mustard oil immediately.
*   **Symptomatic Treatment:** Rest, high-protein diet (to counteract albumin loss), diuretics for edema, and cardiac drugs for heart failure.
*   **Ophthalmology Referral:** Urgent management of glaucoma to prevent permanent blindness.
*   **Vaccination:** **Not applicable**, as this is a chemical intoxication, not a microbial infection. 

#### **5. Prevention and Control**
*   **Agricultural Measures:** Education and motivation of farmers for selective cultivation and the active removal/de-weeding of *Argemone mexicana* plants growing among mustard crops.
*   **Legislative Measures:** Strict enforcement of the **Prevention of Food Adulteration (PFA) Act** against unscrupulous dealers.
*   **Market Regulation:** Banning the sale and purchase of unpacked/loose mustard oil to prevent deliberate local adulteration.

> **Clinical Relevance:** 
> Whenever you see a cluster of patients from the same family or community presenting simultaneously with unexplained sudden bilateral pedal edema, breathlessness, and gastrointestinal symptoms, always take a detailed dietary history. If they consume loose mustard oil, highly suspect Epidemic Dropsy and immediately halt their current cooking oil usage to prevent life-threatening heart failure or irreversible glaucoma.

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
