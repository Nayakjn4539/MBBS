---
status: pending
tags: []
subject: Biochemistry
topic: Metabolism Of Fatty Acids
up: 378
---

# Ketosis

### Definition of Ketosis
Ketosis is a metabolic state characterized by the excessive production and accumulation of [[ketone bodies]] in the body. Under normal physiological conditions, the blood concentration of ketone bodies is very low (< 0.2 mmol/L). When the rate of hepatic synthesis exceeds the capacity of peripheral tissues to utilize them, they accumulate. 

The overall condition of ketosis consists of three cardinal components:
1. **Ketonemia:** Accumulation of ketone bodies in the blood.
2. **Ketonuria:** Excretion of ketone bodies in the urine.
3. **Fruity Odor in Breath:** Due to the exhalation of volatile acetone.

| Ketone Body | Type | Clinical Characteristics |
| :--- | :--- | :--- |
| **Acetoacetate** | Primary | The initial ketone body formed; a moderately strong acid that acts as a primary fuel source for extrahepatic tissues. |
| **Beta-hydroxybutyrate** | Secondary | The most abundant ketone body in the blood during ketosis; formed by the reduction of acetoacetate. |
| **Acetone** | Secondary | Highly volatile, non-metabolizable, and expelled via the lungs causing the characteristic "fruity" breath. |

**Mnemonic to remember the 3 ketone bodies:** **ABA** 
* **A**cetoacetate
* **B**eta-hydroxybutyrate
* **A**cetone

---

### Causes of Ketosis
Ketosis essentially arises when there is a deficiency in available intracellular carbohydrates, leading the body to rely heavily on fat oxidation. 

*   **[[Diabetes Mellitus]] (Untreated):** Specifically Type 1. A lack of [[insulin]] leads to accelerated lipolysis. The body acts as if it is in a fasting state despite hyperglycemia.
*   **[[Starvation]] or Prolonged Fasting:** Dietary glucose is absent. Available [[oxaloacetate]] is diverted to gluconeogenesis, reducing its availability for the [[Citric Acid Cycle|TCA cycle]], forcing acetyl-CoA into [[ketogenesis]].
*   **Dietary Modifications:** High-fat, low-carbohydrate diets (e.g., Atkins diet).
*   **Severe Exercise:** Prolonged exercise in the postabsorptive state.
*   **Pregnancy and Lactation:** Hyperemesis in early pregnancy can mimic starvation. Also seen as "twin lamb disease" in pregnant sheep or ketosis in lactating cattle.

---

### Regulation of Ketogenesis
The formation of ketone bodies is tightly regulated at three crucial levels to match the body's energy demands:

> [!warning] Diagram Alert
> Flowchart illustrating the three levels of ketogenesis regulation: 1. Lipolysis in adipocytes, 2. CPT-I transport in mitochondria, 3. Acetyl-CoA partitioning in the liver

#### Level 1: Regulation of Lipolysis (Adipose Tissue)
*   The availability of [[free fatty acids]] governs ketogenesis. 
*   A low insulin-to-glucagon ratio (seen in fasting or diabetes) activates [[hormone-sensitive lipase]] via [[Adenylyl Cyclase-cAMP System|cAMP]]-dependent pathways. 
*   This accelerates the breakdown of stored triacylglycerol, flooding the liver with free fatty acids.

#### Level 2: Regulation of Entry into Mitochondria 
*   Fatty acids must enter the mitochondria for [[beta-oxidation]]. This entry is controlled by Carnitine Palmitoyltransferase-I (CPT-I).
*   During fasting, the decreased level of insulin leads to reduced activity of [[acetyl-CoA carboxylase]], causing a drop in malonyl CoA levels. 
*   Since malonyl CoA is a potent inhibitor of CPT-I, its reduction relieves this inhibition, allowing a massive influx of fatty acids into the mitochondria for oxidation.

#### Level 3: Partitioning of Acetyl-CoA (Liver)
*   Beta-oxidation produces large amounts of acetyl CoA. 
*   Normally, acetyl CoA enters the TCA cycle by combining with oxaloacetate.
*   However, in fasting or diabetes, oxaloacetate is depleted because it is heavily diverted towards gluconeogenesis.
*   With limited oxaloacetate, the TCA cycle cannot efficiently process the excess acetyl CoA, which is instead shunted into the ketogenic pathway via HMG-CoA synthase.

---

### Clinical Features of Ketosis
*   **Fruity Breath:** Due to the spontaneous decarboxylation of acetoacetate into volatile acetone.
*   **[[Metabolic Acidosis]]:** Acetoacetate and beta-hydroxybutyrate are moderately strong organic acids. Their accumulation depletes the bicarbonate buffer system, leading to a drop in blood pH.
*   **Kussmaul Breathing:** Deep, rapid, and labored breathing ("air-hunger") as a compensatory respiratory mechanism to blow off excess carbon dioxide.
*   **Dehydration and Electrolyte Loss:** Excessive excretion of ketone bodies causes osmotic diuresis, resulting in marked polyuria, polydipsia, and loss of vital electrolytes (sodium and [[potassium]]).
*   **Neurological Depression:** If left untreated, severe acidosis and dehydration lead to increasing drowsiness, confusion, and eventually diabetic coma.

---

### Diagnosis and Laboratory Tests
Diagnosis relies on demonstrating the presence of ketone bodies in body fluids, alongside evaluating blood glucose levels to differentiate the underlying etiology.

| Diagnostic Test | Compounds Detected | Clinical Notes |
| :--- | :--- | :--- |
| **Rothera's test** (Nitroprusside test) | Acetoacetate, Acetone | Yields a characteristic **purple ring**. Highly sensitive for acetoacetate. |
| **Gerhardt's ferric chloride test** | Acetoacetate | Yields a reddish-brown color; less sensitive than Rothera's test. |
| **Benedict's test** | Reducing sugars (e.g., [[Glucose]]) | Used to differentiate between diabetic ketoacidosis (Positive) and starvation ketosis (Negative). |

*Note: None of the standard routine urine tests (Rothera's or Gerhardt's) can detect beta-hydroxybutyrate, despite it being the most abundant ketone body during severe ketosis.*

---

### Complications
1.  **[[Diabetic Ketoacidosis]] (DKA):** A severe, acute, life-threatening metabolic complication of uncontrolled Diabetes mellitus. 
2.  **Severe [[Hypokalemia]]:** Acidosis shifts potassium extracellularly, which is then lost in urine. Treatment with insulin drives potassium back into cells, risking sudden and fatal hypokalemia.
3.  **Cerebral Edema:** Rapid correction of blood glucose and osmolarity can lead to swelling of the brain tissue, particularly in pediatric patients.
4.  **Cardiovascular Collapse:** Secondary to severe dehydration, volume depletion, and ensuing metabolic acidosis.

### Management of Ketoacidosis
1.  **IV Fluid Replacement:** Rapid restoration of intravascular volume with normal saline to combat severe dehydration.
2.  **Insulin Therapy:** Continuous IV infusion of regular insulin suppresses lipolysis, halts ketogenesis, and drives glucose into cells.
3.  **Electrolyte Correction:** Vigilant monitoring and replacement of potassium is critical to prevent arrhythmias as insulin causes an intracellular shift of potassium.
4.  **[[Bicarbonate Buffer|Bicarbonate]] Administration:** Reserved only for extremely severe metabolic acidosis (usually pH < 6.9) due to the risks of paradoxical intracellular acidosis.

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
