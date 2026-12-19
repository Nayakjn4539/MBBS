---
status: pending
tags: []
subject: Pediatrics
topic: Micronutrients In Health And Disease
up: 98
---

# Vitamin B9

### Vitamin B9 ([[Folic Acid]])

#### Biochemistry and Functions
Folic acid (pteroylmonoglutamic acid) is an essential water-soluble vitamin that acts as a precursor to its active coenzyme form, Tetrahydrofolate. It plays a critical role in cellular metabolism, particularly in tissues with a rapid rate of cell division and turnover (e.g., Bone marrow, Intestinal epithelium).
*   **Nucleic Acid Synthesis:** Acts as a vital coenzyme for normal [[DNA Replication|DNA synthesis]] and [[Inhibitors of RNA Synthesis\|RNA synthesis]] by facilitating the formation of the Purine ring and Pyrimidines.
*   **Amino Acid Metabolism:** Intimately involved in intermediary metabolism, working closely with [[Vitamin B12]] (Cobalamin) to convert [[One-Carbon Metabolism\|Homocysteine]] to [[Methionine]].
*   **Fetal Development:** Essential during embryogenesis for the proper closure of the neural tube, heavily reducing the risk of [[Neural tube defects]] like Spina bifida and [[Anencephaly]].

#### Dietary Sources and Daily Requirements
The term "folic" originates from the Latin word *folia* (leaf), indicating its primary natural sources. 
*   **Rich Sources:** Green leafy vegetables, Peas, Fruits, Sunflower seeds, Pulses, and Liver (animal source).
*   *Note on preparation:* Folic acid is easily destroyed by cooking and prolonged storage processes.

**Recommended Daily Allowance (RDA):**
| Age Group | Daily Requirement |
| :--- | :--- |
| **Infants (< 6 months)** | 65 Âµg |
| **Infants (6-12 months)** | 80 Âµg |
| **Children (1-3 years)** | 150 Âµg |
| **Children (4-8 years)** | 200 Âµg |
| **Children (9-13 years)** | 300 Âµg |
| **General Adult/Older Adolescent** | 50-150 Âµg |
| **Periconceptional (High-Risk)** | 4 mg (4000 Âµg) starting 1-3 months before conception |
| **Periconceptional (Standard)** | 0.4 mg (400 Âµg) starting before conception |

#### Etiology of Folate Deficiency
A true dietary deficiency is widespread due to poor cooking practices and high bodily requirements. 

*Mnemonic to remember causes of Folate Deficiency:* **FOLATE**
*   **F** - **Fetal/Growth demands** (Increased requirements in Pregnancy, Prematurity, and rapid childhood growth. Premature infants lack maternal placental transfer that occurs in the last trimester).
*   **O** - **Other drugs** (Anticonvulsants like [[Phenytoin]] inhibit the conversion of dietary folate to absorbable monoglutamates and increase hepatic catabolism).
*   **L** - **Loss or altered flora** (Blind loop syndrome where folate is diverted into bacterial metabolism).
*   **A** - **Absorption defects** ([[Celiac disease]], Short bowel syndrome, chronic gastrointestinal infections). Folate is primarily absorbed in the Duodenum and Jejunum.
*   **T** - **Turnover of cells increased** (States of high cell turnover like Hemolytic anemias, [[Sickle cell anemia]], or exfoliative skin conditions like [[Acute Eczematous Dermatitis|Eczema]]).
*   **E** - **Enzyme antagonists** (Cytotoxic drugs).

#### Clinical Manifestations
Because [[Folate]] is required for cell division, tissues with the fastest rate of cell replacement are affected first.
*   **Hematological:** Leads to [[Megaloblastic anemia]] and Pancytopenia (associated [[Neutropenia]] and Thrombocytopenia).
*   **Gastrointestinal:** [[Acute Diarrhoeal Diseases|Diarrhea]], Glossitis, and mucosal changes.
*   **Dermatological:** Periungual pigmentation and Knuckle pigmentation.
*   **Growth:** [[Failure to thrive]] or poor growth due to cessation of cell division.
*   *Crucial Distinguishing Feature:* **Unlike [[Vitamin B12 deficiency]], Folate deficiency DOES NOT cause Neuropathy (no subacute combined degeneration of the spinal cord).**

#### Diagnosis and Investigations
> [!warning] Diagram Alert
> peripheral blood smear illustrating large, oval macrocytes alongside a hypersegmented neutrophil with 6 or more nuclear lobes

*   **[[Myelophthisic Anemia#Peripheral Blood Smear|Peripheral Blood Smear]]:** Reveals a characteristic Megaloblastic blood picture. 
    *   Presence of Macrocytes (red cell volume > 100 fL).
    *   Hypersegmented neutrophils (5 lobes in at least 5% of neutrophils, or â‰¥6 lobes in a single neutrophil). This is the single most useful early laboratory diagnostic aid.
    *   Nucleated red cells may appear, and the Reticulocyte count is typically low.
*   **Bone Marrow Biopsy:** Shows hypercellularity due to Erythroid hyperplasia and megaloblastic changes.
*   **Folate Assays:** 
    *   Serum folate may be low (<3 Âµg/L) but fluctuates with recent diet. 
    *   Red blood cell folate (< 75 ng/ml) is a far more sensitive and reliable indicator of true tissue/cellular status.
*   **Metabolite Levels (Differentiation from B12):**
    *   Plasma homocysteine: **Elevated**
    *   Methylmalonic acid (MMA): **Normal** (If MMA is elevated, the patient has a Vitamin B12 deficiency).

#### Treatment and Prevention
**Therapeutic Management:**
*   **Dosage:** Oral or parenteral Folic acid at 1 to 5 mg/day. Response is usually rapid, with marked Reticulocytosis (peak rise at 7-10 days) and hemoglobin returning to normal within 4-8 weeks.
*   **Special Warning:** **NEVER treat a Megaloblastic anemia with folic acid alone without ruling out Vitamin B12 deficiency.** High doses of folate can correct the anemia of B12 deficiency but will allow the irreversible neurological damage ([[Vitamin B12 Deficiency#Subacute Combined Degeneration of the Spinal Cord|Subacute combined degeneration of the spinal cord]]) to progress rapidly. 
*   **Cytotoxic Drug Toxicity:** In cases where folate metabolism is blocked by cytotoxic drugs, Folinic acid (Calcium folinate) is administered, as it bypasses the inhibited enzymatic steps.

**Prophylactic Management:**
*   **Pregnancy:** 0.4 mg/day (400 Âµg) starting before conception and continuing throughout pregnancy to prevent Neural tube defects.
*   **High-Risk Pregnancies:** Women with a previous child affected by a Neural tube defect or women taking Antiepileptic drugs must take 4 mg/day periconceptionally.
*   **Chronic Hemolysis:** Patients with conditions like Sickle-cell anemia or [[Thalassemia]] require routine continuous supplementation due to high red cell turnover.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
