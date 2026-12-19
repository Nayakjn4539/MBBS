---
status: pending
tags: []
subject: Pathology
topic: Environmental And Nutritional Diseases
up: 323
---
# Aspirin

### [[Aspirin#Aspirin|Aspirin]] (Salicylates) Toxicity and Pathological Associations

Aspirin (acetylsalicylic acid) is a widely used analgesic, antipyretic, and antiplatelet agent. In the context of environmental and nutritional pathology, aspirin toxicity and adverse reactions can cause significant, sometimes fatal, multi-organ damage. 

> [!warning] Diagram Alert
> A flowchart illustrating the multi-organ pathological effects of aspirin toxicity, including the liver (Reye syndrome), kidney (papillary necrosis), blood (G6PD hemolysis), and CNS (tinnitus)

#### 1. Hepatic Pathology: [[Reye Syndrome]]
Reye Syndrome is a rare, life-threatening condition characterized by fulminant liver failure and [[Urea Cycle|encephalopathy]].
*   **Pathogenesis:** Classically triggered by the administration of aspirin to children suffering from a viral illness (often presenting with [[fever]]). The underlying mechanism is strongly linked to mitochondrial damage within the [[Bilirubin Metabolism|hepatocytes]].
*   **Clinical Features:** Patients rapidly develop nausea, vomiting, and [[Hypoglycemia in neonate|hypoglycemia]] along with elevated liver enzymes. This can aggressively progress to [[coma]] and death. 
*   **Morphology:** Microscopic examination of the liver reveals characteristic microvesicular steatosis (diffuse small-droplet fatty change without significant inflammation).

#### 2. Renal Pathology: [[NSAID-Associated Nephropathy#Renal Papillary Necrosis|Renal Papillary Necrosis]]
Long-term or excessive use of aspirin contributes to a form of chronic tubulointerstitial disease known as analgesic nephropathy.
*   **Pathogenesis:** Chronic analgesic abuse (specifically the long-term combined use of phenacetin and/or aspirin) induces direct toxic damage and ischemic injury to the renal medulla. 
*   **Morphology:** Leads to the development of renal papillary necrosis (necrosis of the renal papillae).
*   **Clinical Presentation:** Typically manifests with gross [[hematuria]] and acute flank pain due to sloughing of the necrotic papillae into the urinary tract.

#### 3. Respiratory Pathology: Aspirin-Intolerant Asthma
While [[bronchial asthma]] is classically an allergic (atopic) condition, there are non-allergic variants triggered by environmental exposures or medications. 
*   **Mechanism:** Aspirin can act as a non-allergic trigger, precipitating severe bronchoconstriction and giving rise to the clinical entity known as aspirin-intolerant asthma. 

#### 4. Hematological Complications
Aspirin affects both the structural integrity of red blood cells (in susceptible individuals) and the functional capacity of platelets.
*   **[[Glucose-6-Phosphate dehydrogenase Deficiency|G6PD Deficiency]]:** In individuals with glucose-6-phosphate dehydrogenase deficiency, aspirin acts as a potent oxidant stress. Exposure overwhelms the red blood cell's ability to neutralize toxic [[Hydrogen Peroxide as Disinfectant\|hydrogen peroxide]], resulting in the denaturation of hemoglobin (forming Heinz bodies) and triggering acute hemolytic anemia. 
*   **Platelet Dysfunction:** Aspirin acts as a systemic antiplatelet drug. While therapeutically beneficial for acute coronary syndrome, it induces a widespread bleeding diathesis. Because of this irreversible platelet inhibition, aspirin must be discontinued at least a week prior to invasive procedures, such as a renal biopsy or [[liver biopsy]], to prevent severe hemorrhage.

#### 5. Central Nervous System (CNS) Toxicity
Systemic overexposure to [[Aspirin (Acetyl Salicylic Acid)|salicylates]] affects the [[central nervous system]] and cranial nerves. 
*   **Clinical Signs:** Classic early symptoms of mild to moderate toxicity include [[tinnitus]] (ringing in the ears) and dizziness.

---

### Summary of Aspirin Induced Organ Pathology

| Organ System | Pathological Condition | Key Clinical/Morphological Features |
| :--- | :--- | :--- |
| **Liver & Brain** | Reye Syndrome | Microvesicular steatosis, hypoglycemia, encephalopathy, coma |
| **Kidney** | Renal Papillary Necrosis | Sloughed papillae, gross hematuria, flank pain |
| **Lungs** | Aspirin-Intolerant Asthma | Non-allergic bronchospasm, [[Common Respiratory symptoms#Dyspnea\|dyspnea]], wheezing |
| **Blood (RBCs)** | Acute Hemolytic Anemia | Seen in G6PD deficiency; presents with [[Glucose-6-phosphate dehydrogenase\|bite cells]] and Heinz bodies |
| **Blood (Platelets)** | Bleeding Diathesis | Irreversible platelet dysfunction, increased bleeding time |
| **CNS** | Salicylate Toxicity | Tinnitus, dizziness |

---

### Mnemonic for Aspirin Adverse Effects

**A-S-P-I-R-I-N**
*   **A**sthma (Aspirin-Intolerant Asthma)
*   **S**teatosis (Microvesicular steatosis in the liver)
*   **P**apillary necrosis (Renal Papillary Necrosis)
*   **I**ntravascular hemolysis (Trigger in G6PD deficiency)
*   **R**eye Syndrome (Liver failure and encephalopathy in children)
*   **I**nhibits platelets (Causes bleeding diathesis)
*   **N**eurological signs (Tinnitus and dizziness)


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
