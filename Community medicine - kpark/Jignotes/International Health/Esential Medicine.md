---
status: Exam2
tags: []
subject: Community medicine - kpark
topic: International Health
up: 188.1
Date: 2026-05-13
Time: 14:19
video link:
---
# Essential Medicines

**Essential medicines** are defined as those drugs that satisfy the priority health care needs of the population. They are carefully selected with due regard to disease prevalence, public health relevance, evidence of clinical efficacy and safety, and comparative cost-effectiveness. 

The core concept dictates that these medicines must be continuously available within the context of functioning health systems. 

*Mnemonic to remember the core features of Essential Medicines:* **The "6 A's"**
1.  **<u>A</u>**vailable at all times.
2.  **<u>A</u>**dequate amounts.
3.  **<u>A</u>**ppropriate dosage forms.
4.  **<u>A</u>**ssured quality.
5.  **<u>A</u>**dequate information provided.
6.  **<u>A</u>**ffordable at a price the individual and the community can afford.

---

### **Criteria for Selection of Essential Medicines**

In India, the National List of Essential Medicines (NLEM) is curated based on specific, stringent requirements. To be included in this list, a medicine must fulfill the following criteria:

1.  **Approval Status:** The medicine must be legally approved and licensed for use in India.
2.  **Public Health Relevance:** It should be useful in treating a disease that is recognized as a major public health problem in the country.
3.  **Scientific Validity:** It must have a proven efficacy and safety profile based on valid scientific evidence.
4.  **Cost-Effectiveness:** The *price of the total treatment* must be considered, rather than just the unit price of the medicine.
5.  **Standardization:** The drug must be aligned with the current standard treatment guidelines for the disease.
6.  **Stability:** It must remain stable under the typical storage and environmental conditions found in India.
7.  **Fixed-Dose Combinations (FDCs) Restriction:** FDCs are generally *not* included unless the combination unequivocally proves an advantage over individual ingredients (such as increasing efficacy, reducing side effects, or significantly improving patient compliance).

*Funny & Useful Mnemonic for Criteria:* **"CLASS-P"** 
To pass the exam of becoming an essential drug, a medicine must take the **CLASS-P** test!
*   **C**ost-effective (evaluating total treatment cost).
*   **L**icensed & approved in India.
*   **A**ligned with current standard treatment guidelines.
*   **S**table under local storage conditions.
*   **S**afe and efficacious (evidence-based).
*   **P**ublic health problem targeted.

---

### **Categories and Names of Essential Medicines**

The essential medicines are systematically categorized according to the level of health care where they are meant to be utilized: **P**rimary, **S**econdary, and **T**ertiary (**P, S, T**). This classification ensures that treatment facilities, available training, and health care personnel appropriately match the drugs provided. 

Below is a well-structured table detailing some of the most critical essential medicines categorized by their therapeutic use:

| **Therapeutic Category** | **Names of Essential Medicines** | **Healthcare Level** |
| :--- | :--- | :--- |
| **General Anaesthetics & Oxygen** | Halothane, Isoflurane, Ketamine, Propofol, Oxygen | S, T (some P) |
| **Analgesics & Antipyretics (NSAIDs)** | Acetylsalicylic acid (Aspirin), Diclofenac, Ibuprofen, Paracetamol | P, S, T |
| **Antiallergics & Anaphylaxis** | Adrenaline, Cetirizine, Dexamethasone, Hydrocortisone, Pheniramine | P, S, T |
| **Antidotes for Poisoning** | Activated charcoal, Atropine, Naloxone, D-Penicillamine, Calcium gluconate | P, S, T |
| **Antibacterials (Beta-lactams & Others)** | Amoxicillin, Ampicillin, Azithromycin, Cefixime, Doxycycline, Metronidazole | P, S, T |
| **Antituberculosis** | Isoniazid, Rifampicin, Pyrazinamide, Ethambutol, Streptomycin | P, S, T |
| **Antimalarials** | Chloroquine, Artesunate, Artemether + Lumefantrine (ACT), Primaquine | P, S, T |
| **Antihypertensives** | Amlodipine, Enalapril, Hydrochlorothiazide, Telmisartan | P, S, T |

---

### **Clinical Relevance**

*   **Rational Use of Resources:** Experience has shown that restricting the national formulary to a carefully selected range of essential medicines results in a higher quality of medical care, better overall management of medicines, and a far more cost-effective use of a country's limited health resources. 
*   **Safety and Pharmacovigilance:** Using a standardized list allows health care providers to closely monitor medicine safety and pharmacovigilance, making it easier to identify and quantify previously unrecognized adverse effects.
*   **The Threat of Counterfeits:** Clinicians must remain highly vigilant regarding *sub-standard* (out of specification) and *counterfeit/falsified* medicines. These fraudulent drugs may contain incorrect active ingredients, no active ingredients, or toxic chemicals (like corn starch or chalk), which critically contribute to antimicrobial resistance, drug-resistant infections, and treatment failures.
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
