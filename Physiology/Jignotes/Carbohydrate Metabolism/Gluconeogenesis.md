---
status: pending
tags: []
subject: Physiology
topic: Carbohydrate Metabolism
up: 711
---

# Gluconeogenesis

### Overview of Gluconeogenesis

Gluconeogenesis is the critical metabolic pathway responsible for the de novo synthesis of [[glucose]] from non-carbohydrate precursors. It is an essential survival mechanism that maintains [[Blood glucose homeostasis|blood glucose]] levels during the fasting phase, starvation, or intense exercise. 

Because tissues such as the [[central nervous system]] (CNS) and cells lacking mitochondria (like [[Red Cells|erythrocytes]]) rely almost exclusively on glucose for [[adenosine triphosphate]] (ATP) production, maintaining blood glucose above a safe threshold (e.g., 60 mg/dL) during fasting is absolutely vital.

*   **Primary Site:** The process occurs predominantly in [[Bilirubin Metabolism|hepatocytes]] of the liver.

> [!warning] Diagram Alert
> flowchart of gluconeogenesis pathway highlighting the 4 key bypass enzymes, non-carbohydrate substrates, and regulatory hormones

### Primary Substrates

During the interdigestive and fasting phases, alternative fuels and breakdown products are mobilized and transported to the liver to serve as substrates for gluconeogenesis:
*   **Lactate:** Produced by anaerobic glycolysis in erythrocytes and actively contracting skeletal muscle.
*   **[[Amino acids]]:** Derived from protein degradation (proteolysis) in skeletal muscle and other tissues.
*   **[[Glycerol]]:** Liberated alongside [[free fatty acids]] during [[lipolysis]] of stored triglycerides in adipocytes. 
*(Note: While free fatty acids provide the ATP necessary to drive gluconeogenesis, they cannot be converted into glucose themselves).*

### Key Enzymes of Gluconeogenesis

Glycolysis and gluconeogenesis share most of their reversible enzymatic steps. However, to reverse the three highly exergonic (irreversible) steps of glycolysis, gluconeogenesis utilizes four specific bypass enzymes:

1.  **Pyruvate carboxylase:** Converts [[pyruvate]] to [[oxaloacetate]] within the [[mitochondria]]. This step is heavily promoted by the accumulation of [[Acetyl-CoA carboxylase|acetyl CoA]] from fatty acid oxidation during fasting.
2.  **[[Phosphoenolpyruvate carboxykinase]] (PEPCK):** Converts oxaloacetate into phosphoenolpyruvate.
3.  **Fructose-1,6-bisphosphatase:** Removes a phosphate group from fructose-1,6-bisphosphate to form fructose-6-phosphate.
4.  **Glucose-6-phosphatase (G6Pase):** Catalyzes the final dephosphorylation of glucose-6-phosphate (G6P) to yield free glucose. This free glucose can then exit the hepatocyte into the bloodstream via the GLUT2 transporter.

> **Mnemonic:** To remember the four key bypass enzymes, use **P**athway **P**roduces **F**resh **G**lucose!
> **P** = Pyruvate carboxylase
> **P** = Phosphoenolpyruvate carboxykinase (PEPCK)
> **F** = Fructose-1,6-bisphosphatase
> **G** = Glucose-6-phosphatase

### Hormonal Regulation

The rate of gluconeogenesis is tightly controlled by the counter-regulatory actions of [[insulin]] versus fasting-state hormones, which adapt cellular metabolism to the body's energy availability.

| Hormone | Effect on Gluconeogenesis | Mechanism of Action |
| :--- | :--- | :--- |
| **Insulin** | **Inhibits** | Promotes an anabolic state during the digestive phase. Insulin-activated Akt kinase phosphorylates and inactivates the FOXO1 transcription factor. This represses the gene expression of glucose-6-phosphatase, thereby preventing the futile cycling of glucose. |
| **[[Glucagon]]** | **Stimulates** | Acts as the primary counter-regulatory hormone during fasting. Released from pancreatic alpha cells, it targets the liver to rapidly increase hepatic glucose output via the adenylyl cyclase-cAMP pathway. |
| **[[Catecholamines]]** | **Stimulates** | [[Epinephrine]] and [[norepinephrine]] respond to acute stress or hypoglycemia. They act via Î²2-adrenergic receptors to stimulate hepatic gluconeogenesis and [[glycogenolysis]], releasing glucose into the blood. |
| **[[Glucocorticoids]]** | **Stimulates** | [[Cortisol]] adapts the body to chronic stress and fasting by increasing the availability of metabolic substrates. It stimulates hepatic gluconeogenesis and causes an increase in plasma glucose levels. |
| **[[Thyroid hormones]]** | **Stimulates** | Both [[thyroxine]] (T4) and [[triiodothyronine]] (T3) increase basal metabolic rate and general metabolism, which includes an upregulation of gluconeogenesis and glucose absorption. |

### Clinical & Physiological Integration

*   **Glucose Sparing:** During a prolonged fasting phase, the body shifts to utilizing [[ketone bodies]] and free fatty acids in tissues like skeletal muscle and eventually the brain. This metabolic shift spares the remaining glucose (newly minted via gluconeogenesis) for tissues that strictly require it, such as erythrocytes. 
*   **[[Diabetes Mellitus]]:** In patients with unmanaged diabetes, a relative or absolute lack of insulin signaling causes counter-regulatory hormones to dominate. This uncontrolled hormonal environment leads to pathologically high rates of hepatic gluconeogenesis and glycogenolysisâ€”causing the liver to inappropriately release large amounts of glucose despite already severe hyperglycemia.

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
