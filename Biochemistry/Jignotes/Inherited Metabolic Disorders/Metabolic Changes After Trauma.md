---
status: pending
tags: []
subject: Biochemistry
topic: Inherited Metabolic Disorders
up: 550
---

# Metabolic Changes After Trauma

### Metabolic Response to Trauma and Stress

Major physical trauma, burns, and surgical procedures rapidly precipitate a **highly catabolic state**. In this state, the body dramatically increases its **metabolic demands** and energy expenditure to supply the necessary substrates for tissue repair and vital organ function. 

#### Hormonal Alterations
The body's primary response to trauma is driven by the elevation of **[[Blood Glucose Regulation#Counter-Regulatory Hormones|counter-regulatory hormones]]**, which directly oppose the anabolic actions of **[[insulin]]**.
*   **[[Cortisol]]**: Released during extended periods of stress, it promotes the transcription of genes encoding enzymes required for **hepatic gluconeogenesis** (such as **[[phosphoenolpyruvate carboxykinase]]**). While initially protective, prolonged release impairs **immune function** and causes excessive damage to bone and muscle.
*   **[[Epinephrine]] and [[Norepinephrine]]**: Stimulate **[[glycogenolysis]]** in the liver and muscle, and promote **[[lipolysis]]** in adipose tissue. 
*   **[[Glucagon]]**: Stimulates hepatic **[[gluconeogenesis]]** and **glycogenolysis**.
*   *Note on Insulin*: The body frequently develops a relative **[[Metabolic Syndrome|insulin resistance]]** during severe trauma, heavily impairing peripheral glucose uptake.

#### Alterations in Macronutrient Metabolism
Trauma initiates a massive shift in how the body processes fuel, shifting from storage (anabolic) to rapid mobilization (catabolic).

1. **[[Metabolic Changes During Lactation#Protein Metabolism|Protein Metabolism]]** 
   *   Trauma and critical illness significantly increase overall **protein requirements**.
   *   Accelerated **muscle proteolysis** occurs to provide free **[[amino acids]]** for **gluconeogenesis** and acute-phase protein synthesis in the liver.
   *   This leads to a profound **negative nitrogen balance** and rapid muscle wasting. 
   *   **Diagnostic Marker**: Marked tissue destruction (such as extensive burns, major surgery, or severe crush trauma) leads to a rapid increase in urinary **beta-aminoisobutyric aciduria**.

2. **[[Metabolic Profile of Adipose Tissue#Carbohydrate Metabolism|Carbohydrate Metabolism]]**
   *   Enhanced glucose production coupled with peripheral insulin resistance creates a state of **stress hyperglycemia**. 
   *   In hypoperfused tissues resulting from hemorrhagic shock or severe trauma, cells shift heavily to anaerobic glycolysis, producing large amounts of lactate and predisposing the patient to **[[Metabolic Acidosis|lactic acidosis]]**.

3. **[[Lipids|Lipid Metabolism]]**
   *   **Lipolysis** in **adipose tissue** is massively upregulated to provide **[[free fatty acids]]** as an alternative fuel source for non-glucose-dependent tissues.
   *   There is a drastically increased requirement for **carnitine** (necessary to shuttle long-chain fatty acids into mitochondria for **[[beta-oxidation]]**) during critical illnesses such as severe sepsis, major burns, and major gastrointestinal surgeries.

#### Fluid and Electrolyte Imbalances
Severe trauma, particularly **crush injuries**, causes massive disruptions to cellular integrity, leading to profound electrolyte shifts.

*   **[[Hyperkalemia]]**: Destruction of massive amounts of tissue (e.g., severe lacerations, fractures, crush injuries) results in the leakage of intracellular **[[potassium]]** into the extracellular fluid.
*   **Clinical Presentation**: Severe hyperkalemia presents with **neuromuscular weakness** and **cardiac toxicity**, which can rapidly deteriorate into **ventricular fibrillation** and **asystole**.

#### Impact on Inherited Metabolic Disorders
In the context of **inherited metabolic disorders**, the intense **catabolic state** triggered by trauma or infection can be life-threatening and precipitate acute metabolic crises.
*   **[[Urea Cycle|Urea Cycle Disorders]]**: Increased protein breakdown overwhelms the defective urea cycle, leading to rapid, severe **[[hyperammonemia]]** and **hepatic encephalopathy**.
*   **[[Maple Syrup Urine Disease]]** (MSUD): Increased protein catabolism causes toxic accumulation of **branched-chain amino acids** (Leucine, Isoleucine, Valine) and their corresponding ketoacids, risking lethal cerebral edema.
*   **Tyrosinemia Type I**: An acute hepatic crisis is commonly heralded by the catabolic state produced by an intercurrent illness, trauma, or fever. 

#### Nutritional Management
Because patients with major trauma are highly catabolic, they are at a severe risk for **protein-energy malnutrition** (PEM). 
*   They frequently require carefully calculated nutritional support via **[[Hyperemesis Gravidarum|enteral nutrition]]** (tube feeding) or **parenteral nutrition** (intravenous feeding) to replenish depleted vitamins, minerals, and nitrogen stores.

---

### Summary of Metabolic Shifts Following Trauma

| Metabolic Parameter | Change Following Trauma | Clinical Consequence |
| :--- | :--- | :--- |
| **[[Glucose]]** | Increased production via **gluconeogenesis** and **glycogenolysis** | **Stress hyperglycemia** |
| **[[Protein\|Proteins]]** | Accelerated **muscle proteolysis** | **Negative nitrogen balance**, **[[Kwashiorkor\|muscle wasting]]**, **beta-aminoisobutyric aciduria** |
| **Lipids** | Increased **lipolysis** | Elevated **free fatty acids**, increased **carnitine** demand |
| **Potassium** | Released from ruptured cells (e.g., **crush injuries**) | **Hyperkalemia**, **[[cardiac arrhythmias]]** |

> [!warning] Diagram Alert
> Flowchart illustrating the hormonal response to trauma (epinephrine, cortisol, glucagon) and the subsequent metabolic shifts in the liver, skeletal muscle, and adipose tissue

> **Mnemonic for the Metabolic Response to Trauma:**
> Remember **"SHOCK"**
> **S**tress hormones elevated (Cortisol, Glucagon, Epinephrine)
> **H**yperglycemia (due to accelerated gluconeogenesis)
> **O**xidation of fats (Increased lipolysis and carnitine demand)
> **C**atabolism of proteins (Muscle wasting, negative nitrogen balance)
> **K**alemia (HyperKalemia from cellular destruction/crush injuries)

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
