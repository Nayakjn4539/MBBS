---
status: pending
tags: []
subject: Dermatology
topic: Bacterial Infections
up: 49
---

# Carbuncles

### [[Carbuncles|Carbuncle]]

**Definition & Etiology**
A carbuncle is a deep-necrotizing bacterial infection that involves multiple adjacent hair follicles and their contiguous tissues. It is essentially an aggregation of multiple [[furuncles]] (boils). The most common causative microorganism responsible for this infection is *[[Staphylococcus aureus]]*.

**Risk Factors**
*   **[[Diabetes mellitus]]:** This is the most significant predisposing factor for the development of a carbuncle.
*   **[[Immunosuppression]]:** Patients on systemic [[Common pre-operarive problems and management#Steroid Therapy|steroid therapy]] or suffering from other immunocompromising states are at an increased risk.

**Clinical Features**
*   **Morphology:** Presents as a deeply seated, highly inflamed, and painful nodule.
*   **Drainage:** The lesion undergoes suppuration and characteristically drains pus through multiple sinuses (which correspond to the involved hair follicles) to the skin surface.
*   **Systemic Symptoms:** The patient frequently presents with constitutional symptoms and may appear toxic. 
*   **Prognosis:** If not properly managed with aggressive treatment, a carbuncle can lead to severe [[Sepsis|septicemia]] and may prove fatal.

> [!warning] Diagram Alert
> illustration showing a cross-section of a carbuncle with deep subcutaneous abscesses connecting to the skin surface via multiple draining sinus tracts

**Diagnosis**
The diagnosis of a carbuncle is primarily clinical, based on the characteristic morphology of a large inflammatory mass with multiple draining points.
*   **Hemogram:** May reveal polymorphonuclear leukocytosis indicative of a severe acute bacterial infection.
*   **Microbiology:** Bacterial culture and sensitivity testing of the purulent discharge are essential, particularly if the patient fails to respond to empiric antibiotic therapy.
*   **Systemic Evaluation:** [[Urine examination]] and [[Blood glucose homeostasis|blood sugar]] estimation are mandatory to rule out or monitor underlying diabetes mellitus.

**Mnemonic for Carbuncle Characteristics: CARS**
*   **C** - **C**ontiguous hair follicles involved.
*   **A** - **A**ggregation of multiple furuncles.
*   **R** - **R**uptures and drains via multiple sinuses.
*   **S** - ***S**taphylococcus aureus* is the primary pathogen.

### Differential Diagnosis: Furuncle vs. Carbuncle

| Feature | Furuncle | Carbuncle |
| :--- | :--- | :--- |
| **Definition** | Deep-seated infection of a single hair follicle and surrounding tissue. | Deep-necrotizing infection of multiple contiguous hair follicles. |
| **Morphology** | Solitary, tender nodule with a single central pus point. | Large, boggy inflammatory mass. |
| **Drainage** | Ruptures through a single opening. | Drains through multiple sinuses. |
| **Systemic Toxicity** | Usually absent or mild. | Commonly present; patient may be highly toxic. |

### Treatment and Management

Because a carbuncle is a deep, potentially life-threatening infection, aggressive medical and surgical management is required. 

**1. General & Supportive Measures**
*   **Local Care:** Cleansing and degerming of the skin with removal of bacteria-laden crusts and debris using saline or potassium permanganate compresses.
*   **Fomentation:** Moist hot fomentation is highly effective in helping the infection to localize and pointing the abscesses.
*   **Comorbidity Management:** Strict monitoring and control of blood glucose levels in patients with diabetes mellitus is critical.

**2. Medical Therapy (Systemic Antibiotics)**
*   **Standard Therapy:** Aggressive treatment with penicillinase-resistant penicillins (such as flucloxacillin or [[cloxacillin]]) is the first-line approach. 
    *   *Regimen example:* 500 mg of cloxacillin given intramuscularly or intravenously four times a day initially, followed by 500 mg of oral cloxacillin four times a day for a requisite period until resolution.
*   **Alternative Agents:** [[Ampicillin]], [[erythromycin]], or cephalexin (e.g., 250 to 500 mg four times a day) can be used in susceptible infections.
*   **MRSA Coverage:** If *Methicillin-resistant Staphylococcus aureus* ([[Staphylococcal infections|MRSA]]) is suspected (due to local resistance patterns, patient risk factors, or treatment failure), therapy must be escalated.
    *   *Severe/Hospitalized:* Intravenous [[vancomycin]] or [[linezolid]].
    *   *Community-Acquired/Outpatient:* Oral [[clindamycin]], trimethoprim-sulfamethoxazole (TMP-SMX), or [[doxycycline]] based on culture sensitivities.

**3. Surgical Intervention**
*   **Incision and drainage:** Essential for deep-seated pockets of pus, although establishing adequate drainage through the multiple loculations can sometimes be difficult.
*   **Debridement:** Surgical debridement of the affected necrotic tissue is often required to promote healing and clear the infectious burden.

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
