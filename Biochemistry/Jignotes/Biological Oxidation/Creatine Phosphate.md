---
status: pending
tags: []
subject: Biochemistry
topic: Biological Oxidation
up: 255
---

# Creatine Phosphate

### **Overview of Creatine Phosphate**
Creatine phosphate (also known as phosphocreatine) is an essential **high-energy phosphate compound** (a phosphagen) that serves as a rapidly mobilizable reserve of high-energy phosphates. It is predominantly found in skeletal muscle, the myocardium (heart muscle), and the brain. 

### **Biosynthesis of Creatine**
The synthesis of the precursor molecule, creatine, takes place mainly in the kidneys and liver, and requires three [[amino acids]]. 

**Mnemonic:** **GAM** (To play the **GAM**e of sports, your muscles need Creatine)
*   **G** – [[Glycine]]
*   **A** – [[Arginine]]
*   **M** – [[Methionine]] (specifically in the form of [[S-adenosylmethionine]] or SAM, acting as a methyl donor)

### **The Lohmann Reaction**
In tissues with sudden and high energy demands, creatine is phosphorylated to creatine phosphate. This reversible reaction acts as an intracellular buffer for [[Adenosine Triphosphate]] (ATP) levels.
*   **Reaction:** Creatine + ATP $\rightleftharpoons$ Creatine Phosphate + Adenosine Diphosphate
*   **Enzyme:** [[Creatine kinase]] (CK), also known as Creatine phosphokinase (CPK).
*   **Directionality:**
    *   *During rest:* The reaction is pushed to the right, transferring phosphate from ATP to store energy as creatine phosphate.
    *   *During active muscle contraction:* The reaction is rapidly pushed to the left, regenerating ATP from ADP to sustain muscle activity during the first few seconds of exertion, before [[glycolysis]] or [[Oxidative Phosphorylation|oxidative phosphorylation]] can catch up.

### **The Creatine Phosphate Shuttle**
Within the context of biological oxidation, the creatine phosphate shuttle is a critical mechanism that links mitochondrial ATP production to cytosolic energy utilization.
*   ATP generated via oxidative phosphorylation exits the mitochondrial matrix into the mitochondrial intermembrane space via the adenine nucleotide translocator.
*   A specific mitochondrial isoenzyme of creatine kinase (**CKm**) transfers the high-energy phosphate from this newly synthesized ATP to creatine, forming creatine phosphate.
*   Creatine phosphate diffuses easily through the outer mitochondrial membrane into the [[cytosol]].
*   In the cytosol, myofibrillar creatine kinase transfers the phosphate from creatine phosphate back to ADP to regenerate ATP locally for [[Mechanism of Skeletal Muscle Contraction|muscle contraction]].
*   The resulting free creatine diffuses back into the [[mitochondria]] to repeat the cycle.

> [!warning] Diagram Alert
> Flowchart showing the Creatine Phosphate Shuttle, illustrating ATP from mitochondrial oxidative phosphorylation being converted to Creatine Phosphate by mitochondrial CK, diffusing to the cytosol, and being converted back to ATP by myofibrillar CK

### **Degradation and Excretion**
*   Creatine phosphate (and free creatine) undergoes a **spontaneous, non-enzymatic cyclization** and loss of water at a constant daily rate (about 1.5–2% of total body creatine reserves) to form **[[Routine urine analysis|creatinine]]**.
*   Creatinine diffuses into the blood, where it is cleared by the kidneys and excreted in the urine. 

### **Clinical Significance**
*   **Myocardial Infarction (Heart Attack):** Creatine kinase exists as various isoenzymes. The **CK-MB** isoenzyme is found predominantly in the heart. Elevated serum levels of CK-MB serve as an important early cardiac biomarker for detecting acute myocardial infarction.
*   **Muscle Dystrophy & Myopathy:** The **CK-MM** isoenzyme is located in skeletal muscle. It is highly elevated in blood plasma during muscle damage, [[rhabdomyolysis]], and [[muscular dystrophies]] (e.g., [[Duchenne muscular dystrophy]]).
*   **[[Renal Function Tests]]:** Because creatinine is produced at a relatively constant rate (directly proportional to a person's total muscle mass) and is excreted almost entirely via [[renal anatomy and Physiology#Glomerular Filtration|glomerular filtration]], serum creatinine levels and creatinine clearance are standard, reliable clinical markers for evaluating the glomerular filtration rate ([[Measurement of GFR|GFR]]) and overall [[Kidney function tests\|kidney function]].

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
