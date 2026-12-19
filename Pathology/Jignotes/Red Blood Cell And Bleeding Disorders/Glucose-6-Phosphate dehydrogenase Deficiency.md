---
status: pending
tags: []
subject: Pathology
topic: Red Blood Cell And Bleeding Disorders
up: 482
---

# Glucose-6-Phosphate dehydrogenase Deficiency

### Definition and Genetics
Glucose-6-Phosphate dehydrogenase deficiency ([[Glucose-6-Phosphate dehydrogenase Deficiency|G6PD deficiency]]) is an inherited enzymopathy of the red blood cells characterized by episodic hemolytic anemia upon exposure to [[oxidative stress]].

*   **Inheritance:** Inherited as an X-linked recessive trait. It predominantly affects males, while females are typically asymptomatic carriers (unless homozygous or subjected to skewed X-inactivation/Lyonization).
*   **Epidemiology:** Highly prevalent in African, Mediterranean, and Asian populations. The genetic defect confers an evolutionary survival advantage by offering protection against Plasmodium falciparum malaria.
*   **Common Variants:** More than 400 biochemical variants exist. Common variants in India include G6PD Mediterranean, G6PD Kerala-Kalyan, and G6PD Odisha.

### Pathogenesis and Biochemical Basis
Normally, [[Red Cells|erythrocytes]] lack mitochondria and rely heavily on the [[hexose monophosphate shunt]] (HMP shunt) to handle oxidative stress.

1.  **Normal Physiology:** The G6PD enzyme catalyzes the first step of the HMP shunt, converting Glucose-6-phosphate to 6-phosphogluconate and reducing NADP to [[NADPH]].
2.  **Role of NADPH:** NADPH acts as a vital cofactor for [[glutathione reductase]], which converts oxidized glutathione (GSSG) back into reduced glutathione (GSH).
3.  **Antioxidant Defense:** GSH is utilized by glutathione peroxidase to neutralize toxic [[Hydrogen Peroxide as Disinfectant|hydrogen peroxide]] (H2O2) into water, protecting the red cell membrane from oxidant injury.
4.  **Pathology of Deficiency:** In G6PD deficiency, older red blood cells are rapidly depleted of the enzyme. A lack of GSH leads to the accumulation of hydrogen peroxide and other [[reactive oxygen species]].
5.  **Hemolysis Mechanism:**
    *   **Extravascular Hemolysis:** Oxidative stress causes denaturation and precipitation of globin chains, forming rigid intracellular inclusions called Heinz bodies. As these cells pass through the [[spleen]], splenic macrophages selectively "bite" out the Heinz bodies, producing [[Glucose-6-phosphate dehydrogenase|bite cells]] and blister cells (hemi-ghost cells). These damaged cells undergo premature destruction.
    *   **Intravascular Hemolysis:** Severe oxidant damage also causes peroxidation of membrane lipids, leading to direct cellular rupture within the blood vessels.

> [!warning] Diagram Alert
> Flowchart depicting the Hexose Monophosphate Shunt (HMP shunt), showing the normal role of G6PD in generating NADPH, maintaining reduced glutathione (GSH), and detoxifying toxic hydrogen peroxide (H2O2) versus the deficient state.

### Clinical Features and Triggers
Patients are typically completely asymptomatic until exposed to an external oxidant trigger. When exposed, they develop acute hemolytic crisis manifesting as sudden onset jaundice, pallor, dark urine (hemoglobinuria), and back pain. It can also present as [[neonatal jaundice]].

**Mnemonic for Oxidant Triggers:** **"S-A-F-E"** things to avoid!
*   **S**ulfa drugs (e.g., [[Sulfonamides]], [[Dapsone]])
*   **A**ntimalarials (e.g., [[Primaquine]]) & Analgesics ([[Aspirin#Aspirin|Aspirin]])
*   **F**ava beans (Ingestion causes a severe reaction known as Favism)
*   **E**xtra stress: **Infections** (Most common trigger! e.g., [[Acute viral Hepatitis|viral hepatitis]], [[pneumonia]]) & Environmental toxins (e.g., Naphthalene balls)

### WHO Classification of G6PD Variants
The [[World Health Organization#World Health Organization|World Health Organization]] classifies G6PD variants based on the level of enzyme activity and clinical severity:

| Class | Enzyme Activity | Clinical Manifestation |
| :--- | :--- | :--- |
| **Class I** | Severely deficient (<5%) | Chronic nonspherocytic hemolytic anemia |
| **Class II** | Severely deficient (<10%) | Severe episodic acute hemolytic anemia |
| **Class III** | Moderate deficiency (10–60%) | Mild to moderate hemolysis only upon severe oxidant stress |
| **Class IV** | Normal activity (60–100%) | Asymptomatic (Wild-type/Normal) |
| **Class V** | Increased activity (>100%) | Asymptomatic |

### Laboratory Diagnosis

#### 1. Complete Blood Count (CBC) and Red Cell Indices
*   Typically shows a normocytic normochromic anemia during acute attacks.
*   Mild macrocytosis may be present during the recovery phase due to a brisk reticulocytosis (increased reticulocyte count).

#### 2. Peripheral Blood Smear 
The morphology of red cells is highly characteristic during an acute hemolytic episode:
*   **Bite cells (Degmacytes):** Cells with semi-circular margins bitten out by [[macrophages]].
*   **Blister cells (Hemi-ghost cells):** Red cells in which the hemoglobin is condensed to one side, leaving an empty blister-like space on the other.
*   **Fragmented red cells** and occasional **spherocytes**.
*   **Polychromasia** reflecting bone marrow response.

#### 3. Special Stains
*   **Supravital stains** (e.g., New methylene blue, Methyl violet, or Brilliant cresyl blue) are used to visualize **Heinz bodies** (denatured precipitated hemoglobin attached to the inner red cell membrane). *Note: Heinz bodies are NOT visible on routine Romanowsky/Giemsa stains.*

#### 4. Biochemical Markers of Hemolysis
*   **Serum:** Increased [[Bilirubin Metabolism|unconjugated bilirubin]], elevated [[lactate dehydrogenase]] (LDH), and markedly decreased or absent serum haptoglobin.
*   **Urine:** Positive for hemoglobinuria and hemosiderinuria (indicative of [[Pre-Hepatic Jaundice|intravascular hemolysis]]).

#### 5. Specific Tests for G6PD Enzyme
*   **Fluorescent spot test:** The most widely used rapid screening test. Normal RBCs convert NADP to NADPH, which fluoresces under UV light. In G6PD deficiency, fluorescence is absent or markedly delayed.
*   **Methemoglobin reduction test:** A visual dye-based screening test.
*   **Dye decolorization test:** Another rapid screening alternative based on the time taken to decolorize a dye.
*   **Quantitative spectrophotometric enzyme assay:** The definitive and gold-standard confirmatory test that directly measures G6PD enzyme activity.

*Clinical Pearl:* Screening tests should ideally be performed *after* the acute hemolytic episode has resolved (usually 2-3 weeks later). During acute hemolysis, the oldest enzyme-deficient red cells are destroyed, and the bone marrow releases young [[reticulocytes]] which have normal or higher G6PD activity, potentially leading to a false-negative result.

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
