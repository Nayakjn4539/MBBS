---
status: pending
tags: []
subject: Physiology
topic: Anemias
up: 440
---

# Pernicious Anemia

#### Definition and Etiology
Pernicious anemia is a specific type of [[megaloblastic anemia]] (a subset of [[macrocytic normochromic anemia]]) that arises due to a profound deficiency of [[Vitamin B12]] (also known as the extrinsic factor of Castle). 
*   The fundamental defect is the failure of the stomach to produce Intrinsic Factor, a glycoprotein absolutely essential for the gastrointestinal absorption of Vitamin B12.
*   The underlying cause is typically an autoimmune disease characterized by autoantibodies that target and destroy the gastric parietal cells of the stomach lining. 
*   This targeted destruction leads to gastric atrophy or chronic gastritis, resulting in the cessation of Intrinsic Factor and [[Nitric Acid and Hydrochloric Acid|hydrochloric acid]] secretion.

> [!warning] Diagram Alert
> Pathophysiology flowchart demonstrating the autoimmune destruction of gastric parietal cells, leading to a lack of Intrinsic Factor, the subsequent failure of Vitamin B12 absorption in the terminal ileum, and the ultimate development of megaloblastic anemia and demyelination

#### Pathophysiology of Vitamin B12 Absorption
Understanding the normal absorption process highlights exactly where the failure occurs in pernicious anemia:
1.  **Normal Secretion:** [[Parietal cells]] in the [[oxyntic glands]] of the stomach normally synthesize and secrete Intrinsic Factor.
2.  **Complex Formation:** Dietary Vitamin B12 binds chemically with Intrinsic Factor in the gastrointestinal tract to form the IF-B12 complex.
3.  **Receptor Binding:** This complex travels to the terminal ileum, where it binds specifically to a lipoprotein receptor called cubilin.
4.  **Cellular Uptake:** The entire complex is absorbed into the bloodstream via [[endocytosis]].
*   *In pernicious anemia:* The absence of parietal cells means no Intrinsic Factor is available. Without it, only about 1/50th of dietary Vitamin B12 can be absorbed, leading to profound systemic deficiency regardless of dietary intake.

#### Clinical Manifestations
The severe deficiency of Vitamin B12 disrupts cellular processes body-wide, notably in rapidly dividing cells and neuronal tissues:

*   **Hematological Symptoms:**
    *   Vitamin B12 is necessary for DNA synthesis and the rapid proliferation of erythroblasts in the bone marrow.
    *   A deficiency slows red blood cell reproduction, causing the marrow to produce oversized, bizarrely shaped, and highly fragile red blood cells known as megaloblasts.
    *   These abnormal cells rupture easily in the circulation, resulting in a severe, life-threatening [[Definition and Classification of Anemia|anemia]].
*   **Neurological Symptoms:**
    *   [[Vitamin B12 deficiency]] triggers the demyelination of large nerve fibers in the spinal cord, specifically affecting the posterior and lateral columns.
    *   Patients experience a loss of peripheral sensation, [[Inherited Peripheral Neuropathy|peripheral neuropathy]], and in advanced or severe cases, complete paralysis.
    *   *Clinical Pearl:* The presence of these prominent neurological defects helps distinguish pernicious anemia from other forms of megaloblastic anemia (such as pure folic acid deficiency).

> **Mnemonic:** Remember **"PIN"** for the core triad of **Pernicious Anemia**:
> **P**arietal cell destruction (Autoimmune)
> **I**ntrinsic factor deficiency
> **N**eurological demyelination

#### Diagnosis and Laboratory Findings
| Diagnostic Focus | Typical Findings |
| :--- | :--- |
| **Peripheral Blood Smear** | Reveals macrocytosis (enlarged red blood cells) corresponding to macrocytic normochromic anemia. |
| **Bone Marrow Aspirate** | Demonstrates the presence of large, abnormal megaloblasts. |
| **Gastric Function Tests** | The **histamine test** is classically used in the diagnosis to confirm achlorhydria (absence of gastric acid output) resulting from parietal cell destruction. |
| **Immunology / Serology** | Blood tests reveal autoantibodies directed against gastric parietal cells. |

#### Treatment and Monitoring
*   Because the gastrointestinal tract cannot absorb the vitamin without Intrinsic Factor, treatment relies on the parenteral (injectable) administration of Vitamin B12.
*   **The [[Reticulocyte Response]]:** When Vitamin B12 therapy is initiated, the bone marrow rapidly resumes normal [[erythropoiesis]]. This is clinically observed as a sharp and sudden increase in the [[Red Cells|reticulocyte count]] in the peripheral blood. This phenomenon, known as the reticulocyte response, is a key indicator of effective treatment and marrow recovery.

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
