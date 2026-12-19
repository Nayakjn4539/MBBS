---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 440
---

# Agranulocytosis

### Agranulocytosis and Neutropenia

Agranulocytosis is an extreme and severe form of [[neutropenia]] characterized by a marked reduction in the number of circulating [[Leukocyte Classification#Neutrophils|neutrophils]]. Patients with this condition are rendered highly susceptible to severe, life-threatening bacterial infections and fungal infections. 

**Definition and Grading**
Neutropenia is formally defined as a reduction in the absolute neutrophil count (calculated as the total white blood cell count multiplied by the percentage of segmented neutrophils and band forms) below 1.5 × 10^9/L (1500/cu mm). 

The severity of neutropenia is graded numerically based on the absolute neutrophil count:

| Severity Grade | Absolute Neutrophil Count |
| :--- | :--- |
| **Mild Neutropenia** | 1000 - 2000 / µL |
| **Moderate Neutropenia** | 500 - 1000 / µL |
| **Severe Neutropenia / Agranulocytosis** | < 500 / µL (0.5 × 10^9/L) |

> [!warning] Diagram Alert
> A flowchart illustrating the calculation of the absolute neutrophil count from total leukocyte count and differential percentages

### Etiology and Pathogenesis

The causes of agranulocytosis and neutropenia can be broadly divided into two major pathophysiologic mechanisms: decreased production in the bone marrow and increased peripheral destruction or sequestration. 

**1. Decreased Bone Marrow Production**
*   **[[Aplastic anemia]]:** A primary hematopoietic stem cell disorder (idiopathic, inherited, or secondary) that leads to generalized marrow suppression and pancytopenia.
*   **Bone marrow infiltration:** Space-occupying lesions in the marrow replace normal hematopoietic cells. Causes include acute leukemia (due to marrow infiltration by leukemic cells), [[lymphoma]], [[multiple myeloma]], metastatic carcinoma, and granulomatous diseases (e.g., [[tuberculosis]], [[sarcoidosis]]).
*   **Myelodysplastic syndromes (MDS):** Characterized by progressive cytopenias and ineffective hematopoiesis.
*   **Nutritional deficiencies:** [[Megaloblastic anemia]] (due to [[Vitamin B12 deficiency]] or [[Folic Acid|folate deficiency]]) causes ineffective granulopoiesis.
*   **Drugs and Chemicals:** Toxic injury to the bone marrow is a very common cause. 
    *   *Dose-related toxicity:* Cytotoxic drugs (chemotherapy).
    *   *Idiosyncratic drug reactions:* [[Chloramphenicol]], [[sulfonamides]], NSAIDs (e.g., phenylbutazone, [[indomethacin]]), [[antithyroid drugs]], [[furosemide]], phenothiazines, allopurinol, and oral antidiabetics.
    *   *Chemical exposure:* Benzene toxicity.
*   **Radiation:** Exposure to [[Radiation Carcinogenesis#Ionizing Radiation|ionizing radiation]] suppresses marrow function.

*Mnemonic for common idiosyncratic drugs causing Agranulocytosis: **C-A-P-S***
*   **C** - Chloramphenicol
*   **A** - Antithyroid drugs / Allopurinol
*   **P** - Phenothiazines / Phenylbutazone
*   **S** - Sulfonamides

**2. Increased Peripheral Destruction or Sequestration**
*   **[[Spleenomegaly and Hypersplenism#Hypersplenism|Hypersplenism]]:** Excessive sequestration and destruction of granulocytes in an enlarged [[spleen]] (splenomegaly).
*   **Autoimmune destruction:** Immune-mediated destruction of neutrophils, seen in conditions like [[systemic lupus erythematosus]].
*   **Infections:** Overwhelming systemic infections can rapidly consume neutrophils. Implicated viral and bacterial agents include Hepatitis viruses, [[Epstein-Barr virus]], and Mycobacteria.

> [!warning] Diagram Alert
> Flowchart categorizing the etiology of Agranulocytosis into decreased marrow production (drugs, toxins, infiltration, aplasia) versus increased peripheral destruction (hypersplenism, autoimmune, infections)

### Clinical Features

*   Patients typically present with symptoms related to extreme susceptibility to infections due to the lack of neutrophils.
*   Common clinical presentations include high-grade fever, chills, severe pharyngitis, and ulcerations of the oral mucosa.
*   There is a heightened risk for severe localized and systemic bacterial infections such as [[pneumonia]] and [[pyelonephritis]].

### Laboratory Diagnosis

**1. Blood Evaluation**
*   **Complete blood count (CBC):** Reveals a severe reduction in the absolute neutrophil count (< 500/µL). Associated [[Definition and Classification of Anemia|anemia]] and [[Drug Induced Thrombocytopenia\|thrombocytopenia]] may be present if the underlying cause is generalized marrow failure (e.g., aplastic anemia).
*   **[[Myelophthisic Anemia#Peripheral Blood Smear|Peripheral blood smear]]:** Shows a marked paucity or complete absence of neutrophils and band forms.

**2. Bone Marrow Examination**
*   **Bone marrow aspiration and Bone marrow biopsy:** Essential for identifying the underlying etiology.
    *   *Hypocellular marrow/Dry tap:* Suggests aplastic anemia or [[myelofibrosis]].
    *   *Hypercellular marrow with blasts:* Indicates acute leukemia (e.g., [[acute myeloid leukemia]]).
    *   *Marrow infiltration:* Demonstrates replacement by metastatic carcinoma, lymphoma, or granulomas.
*   Bone marrow examination is also utilized for post-treatment follow-up to assess the recovery of hematopoiesis in patients treated for agranulocytosis.

**3. Additional Workup**
*   A detailed drug history is mandatory to identify potential offending pharmacological agents.
*   Viral serology and autoantibody testing (e.g., antinuclear antibodies) may be indicated if infectious or autoimmune etiologies are suspected.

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
