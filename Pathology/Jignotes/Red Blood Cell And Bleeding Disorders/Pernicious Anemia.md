---
status: pending
tags: []
subject: Pathology
topic: Red Blood Cell And Bleeding Disorders
up: 492
---

# Pernicious Anemia

Pernicious anemia is a specific, severe form of [[megaloblastic anemia]] caused by an autoimmune disorder that leads to chronic atrophic gastritis, achlorhydria, and a profound loss of gastric intrinsic factor. This ultimately results in [[vitamin B12 deficiency]] and defective [[DNA Replication|DNA synthesis]]. 

#### Epidemiology
*   **Age:** Most commonly presents in the older age group, typically in the 5th to 8th decades of life. 
*   **Gender:** Females are affected more frequently than males, with a ratio of 1.5:1.
*   **Demographics:** It is particularly common in individuals of European or African ancestry and is considered rare in India. A genetic predisposition is highly suspected.

#### Etiopathogenesis
The core pathology lies in the autoimmune destruction of the gastric mucosa.
1.  **Autoantibody Production:** The body produces autoantibodies targeted against [[parietal cells]] and [[Vitamin B12|intrinsic factor]].
2.  **Mucosal Destruction:** There is a dense infiltration of the stomach wall (body and fundus) by [[lymphocytes]] and plasma cells. This leads to the destruction of parietal cells and replacement by mucous cells or intestinal metaplasia.
3.  **Loss of Intrinsic Factor:** The resulting chronic atrophic gastritis causes a failure in the production of intrinsic factor. 
4.  **Malabsorption:** Normally, vitamin B12 binds to intrinsic factor to be absorbed in the ileum. Without it, vitamin B12 absorption completely halts.
5.  **Hematopoietic Failure:** The lack of vitamin B12 impairs DNA synthesis in rapidly dividing cells, leading to ineffective [[erythropoiesis]] and the morphological hallmarks of megaloblastic anemia.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of pernicious anemia from autoimmune destruction of parietal cells to the development of megaloblastic anemia

#### Clinical Features
The onset of the disease is typically insidious and gradually progressive.

*   **Classic Triad:** Patients classically present with weakness, sore throat, and paresthesias.
*   **Gastrointestinal Manifestations:** Patients often develop a painful, red, "beefy" tongue (glossitis) due to epithelial atrophy.
*   **Neurological Manifestations:** Vitamin B12 is strictly required for the synthesis of myelin lipids. Its deficiency causes severe neurological deficits,:
    *   **Peripheral neuropathy:** Bilateral demyelinating sensorimotor neuropathy presenting with a "glove and sock" distribution of numbness and paresthesia.
    *   **Subacute combined degeneration:** Demyelination of the dorsal (posterior) and lateral columns of the spinal cord. 
    *   **Symptoms:** This degeneration manifests as sensory ataxia, an uncoordinated gait, spastic paraparesis, and severe impairment of vibration and position sense.

> [!warning] Diagram Alert
> Cross-section of the spinal cord showing demyelination (highlighted areas) of the posterior and lateral columns in vitamin B12 deficiency

> **Mnemonic for Pernicious Anemia Features:**
> Remember **P.A.N.E.M.I.A.**
> *   **P** - **P**arietal cell destruction
> *   **A** - **A**chlorhydria / **A**utoantibodies
> *   **N** - **N**eurological manifestations (Subacute combined degeneration)
> *   **E** - **E**nlarged RBCs (Macro-ovalocytes)
> *   **M** - **M**ethylmalonic acid elevated
> *   **I** - **I**ntrinsic factor deficiency
> *   **A** - **A**trophic gastritis

#### Laboratory Findings and Diagnosis

**Table 1: Hematological Findings in Pernicious Anemia**

| Parameter | Key Findings |
| :--- | :--- |
| **[[Myelophthisic Anemia#Peripheral Blood Smear\|Peripheral Blood Smear]]** | Pancytopenia (decreased RBCs, WBCs, platelets).<br>RBCs: Macro-ovalocytes (large, egg-shaped red cells without central pallor), marked anisopoikilocytosis.<br>Inclusions: Howell-Jolly bodies, Cabot rings, and basophilic stippling.<br>WBCs: Hypersegmented neutrophils (having 5 or more nuclear lobules). |
| **Red Cell Indices** | Mean corpuscular volume (MCV) is markedly elevated (>100 fL).<br>MCH is usually normal or increased, MCHC is normal. |
| **Bone Marrow Aspirate** | Markedly hypercellular with reversed M:E ratio.<br>Erythropoiesis: Megaloblasts showing nuclear-cytoplasmic asynchrony (sieve-like, immature chromatin despite hemoglobinized cytoplasm).<br>Myelopoiesis: Giant metamyelocytes and band forms. |

**Table 2: Biochemical and Specific Diagnostic Tests**

| Test | Diagnostic Significance |
| :--- | :--- |
| **Serum Vitamin B12** | Markedly reduced. (Note: Serum B12 and folate assays alone have poor sensitivity and specificity). |
| **Serum Methylmalonic acid & [[One-Carbon Metabolism\|Homocysteine]]** | Both are elevated. Raised serum methylmalonic acid is the most sensitive indicator of vitamin B12 deficiency. |
| **Autoantibodies Profile** | **Anti-intrinsic factor antibodies:** Present in ~50% of cases but are highly specific (confirmatory) for pernicious anemia.<br>**Anti-parietal cell antibodies:** Present in ~90% of cases (highly sensitive) but lack specificity. |
| **Gastric Analysis** | Reveals achlorhydria (even post-histamine/pentagastrin stimulation), reduced serum pepsinogen I (<30 mg/L), and compensatory raised serum gastrin (>200 mg/L). |
| **[[Schilling Test]]** | Assesses vitamin B12 absorption. Demonstrates deficient absorption of radiolabeled B12 that is completely *corrected* by the addition of oral intrinsic factor. |

#### Complications and Treatment
*   **Complications:** Patients with the underlying chronic atrophic gastritis and metaplasia are at a significantly increased risk of developing gastric polyps and gastric carcinoma. 
*   **Treatment:** Management consists of parenteral (or high-dose oral) vitamin B12 replacement therapy. 
*   **Prognosis:** Administration of vitamin B12 leads to a rapid outpouring of reticulocytes (within ~5 days) and cures the [[Definition and Classification of Anemia|anemia]]. It halts or partially reverses the peripheral neuropathy, provided irreversible damage has not occurred. However, the gastric mucosa atrophy and the increased risk for gastric carcinoma are unaffected, mandating regular follow-up and surveillance.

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
