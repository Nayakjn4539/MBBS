---
status: pending
tags: []
subject: Pediatrics
topic: Diseases Of Gastro-Intestinal System And Liver
up: 274
---

# Cow Milk Protein Allergy

### Cow's Milk Protein Allergy (CMPA)

**Overview**
Cow's milk protein allergy (CMPA) is the most common food allergy encountered in infancy and early childhood. It is characterized by an abnormal immune-mediated reaction (either IgE-mediated, non-IgE-mediated, or mixed) to the antigenic proteins found in cow's milk. CMPA is an important cause of chronic diarrhea and malabsorption in the pediatric population. 

#### Etiology and Risk Factors
*   **Genetic Predisposition**: The risk of developing CMPA significantly increases if there is a strong family history of atopy.
*   **Associated Allergies**: A majority of infants allergic to cow's milk also demonstrate allergies to egg protein. Furthermore, 20% of children with CMPA exhibit cross-reactivity with soya protein.

#### Clinical Features
The clinical presentation of CMPA is highly variable, affecting multiple organ systems. Symptoms can range from mild intolerances to severe, life-threatening [[anaphylaxis]].

*   **Gastrointestinal Manifestations**:
    *   [[Vomiting]] and regurgitation.
    *   [[Acute Diarrhoeal Diseases|Diarrhea]], which may be chronic, watery, or contain [[blood]].
    *   Abdominal pain and colic.
    *   Can lead to protein-losing enteropathy and subsequent [[Plasma Proteins|hypoalbuminemia]].
*   **Dermatological Manifestations**:
    *   [[Urticaria]] (hives).
    *   Angio-oedema.
    *   Atopic eczema (often associated with milk allergy in wheezy infants).
*   **Respiratory Manifestations**:
    *   [[Stridor]].
    *   [[Common Respiratory symptoms#Wheezing|Wheezing]] and bronchospasm.
*   **Systemic Manifestations**:
    *   Anaphylaxis (a sudden, life-threatening systemic reaction).
    *   Behavioral changes and excessive irritability.
    *   Weight loss or [[failure to thrive]] secondary to malabsorption.

*Mnemonic for CMPA Symptoms:* **"C-M-P-A"**
*   **C**utaneous signs (urticaria, [[Acute Eczematous Dermatitis|eczema]]) & **C**olic
*   **M**alabsorption & **M**ucus/blood in stool
*   **P**ain (abdominal pain) & **P**rotein-losing enteropathy
*   **A**naphylaxis & **A**irway issues (stridor, wheezing)

> [!warning] Diagram Alert
> Flowchart demonstrating the diagnostic approach to Cow's Milk Protein Allergy including withdrawal and challenge

#### Diagnosis and Investigations
While clinical history is paramount, the diagnostic process heavily relies on dietary manipulation. Routine investigations are rarely of definitive value but can support the diagnosis.

*   **Gold Standard**: A therapeutic trial of food withdrawal (elimination diet), followed by the recurrence of symptoms upon subsequent challenge with the offending antigen, is the gold standard for diagnosis. If there is a history of severe allergic reactions (e.g., anaphylaxis), food challenges must be conducted in a hospital setting under strict medical supervision.
*   **Laboratory and Adjunct Tests**:
    *   **Blood Tests**: May show [[Pulmonary Eosinophilia|eosinophilia]] or raised food-related blood IgE levels.
    *   **Skin Prick Tests**: May yield positive results indicating sensitization, though not universally definitive.
    *   **Stool Examination**: May show features of malabsorption (e.g., fat globules) and occult blood in cases of chronic diarrhea.

#### Management
The cornerstone of management is the strict avoidance of the offending antigens.

**1. Dietary Exclusion**
*   Strict exclusion of cow's milk protein from the child's diet.

**2. Formula Alternatives**
For infants who are not exclusively breastfed, appropriate milk substitutes are required:
*   **Recommended**: Hypoallergenic formulae are the standard of care. These consist of:
    *   **Highly hydrolysed feeds**: Formulated from highly hydrolysed cow's milk.
    *   **Elemental feeds**: Composed entirely of [[amino acids]], used for severe cases.
*   **Not Recommended**:
    *   **Soy Milks**: Due to high cross-reactivity (20%), soya formulas are not routinely recommended, particularly in infants under 6 months of age due to concerns regarding plant oestrogens.
    *   **Goat or Sheep Milk**: Contraindicated due to a high solute load, similar immunogenic potential to cow's milk, and concerns regarding sterility.

| Formula Type | Recommendation in CMPA | Rationale |
| :--- | :--- | :--- |
| **Highly Hydrolysed Formula** | **First-line choice** | Proteins are broken down to prevent immune recognition. |
| **Amino Acid (Elemental) Formula**| **Reserved for severe/refractory cases**| Contains no intact proteins/peptides; completely non-allergenic. |
| **Soy Formula** | **Not recommended < 6 months** | 20% cross-reactivity risk; contains phytoestrogens. |
| **Goat/Sheep Milk** | **Contraindicated** | High cross-reactivity; inadequate nutritional/solute profile. |

#### Prognosis
The long-term prognosis for CMPA is generally excellent. The majority of children outgrow the allergy:
*   Most children will develop tolerance and outgrow the allergy between 2 to 5 years of age.
*   Specifically, up to 90% of infants with cow's milk allergy become tolerant by the age of 3 years. 
*   In a very small minority, the allergy remains a lifelong condition.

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
