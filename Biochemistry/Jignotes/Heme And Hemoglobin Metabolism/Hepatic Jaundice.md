---
status: pending
tags: []
subject: Biochemistry
topic: Heme And Hemoglobin Metabolism
up: 566
---

# Hepatic Jaundice

### Hepatic Jaundice (Hepatocellular Jaundice)

**Hepatic jaundice** (also known as **[[Bilirubin Metabolism|hepatocellular jaundice]]**) is a clinical condition resulting from dysfunction or damage to the **hepatocytes** (liver parenchymal cells). This damage profoundly impairs the liver's ability to uptake, conjugate, and secrete **[[bilirubin]]**, leading to distinct clinical and biochemical manifestations. 

#### Etiology (Causes of Hepatocellular Damage)
The destruction or impairment of **liver parenchyma** can be caused by various pathogenic factors:
*   **Infections:** **Viral hepatitis** (Hepatitis A, B, C, D, E), which is the most common cause.
*   **Hepatotoxins & Poisons:** **Carbon tetrachloride**, **chloroform**, **[[acetaminophen]]** toxicity, phosphorus, and **Amanita mushroom poisoning**.
*   **Chronic Liver Diseases:** **[[Chronic Liver Disease|Cirrhosis]]** of the liver, **[[autoimmune hepatitis]]**.
*   **Systemic Conditions:** Severe **cardiac failure** leading to hepatic congestion and hypoxia.

#### Pathophysiology of Bilirubin Alterations
Hepatic jaundice presents a unique "mixed" picture of impaired bilirubin metabolism due to a dual mechanism:
1.  **Impaired Uptake and Conjugation:** Damaged **hepatocytes** lose their efficiency in taking up **unconjugated bilirubin** from the blood and conjugating it with **[[glucuronic acid]]**. This leads to a buildup of water-insoluble **unconjugated bilirubin** in the systemic circulation.
2.  **Intrahepatic Micro-obstruction (Cholestasis):** The active inflammatory response and cellular edema (swelling of hepatocytes) compress the fine **intracellular canaliculi** and biliary radicles. The **[[Conjugated Billirubin#Conjugated Bilirubin|conjugated bilirubin]]** that *does* manage to get synthesized cannot effectively flow into the bile ducts. Instead, it regurgitates back into the hepatic veins, lymphatics, and the systemic blood. This leads to an elevation of water-soluble **conjugated bilirubin** in the blood.

> [!warning] Diagram Alert
> Flowchart demonstrating the dual mechanism of elevated conjugated and unconjugated bilirubin in hepatocellular jaundice due to hepatocyte damage and intrahepatic micro-obstruction

#### Clinical Features
*   Yellowish discoloration of the **[[sclera]]**, skin, and mucous membranes.
*   Constitutional symptoms such as **nausea**, **anorexia** (loss of appetite), and **malaise**.
*   Excretion of dark-colored urine.
*   Passage of pale or clay-colored stools. 

#### Biochemical Findings and Laboratory Diagnosis
Laboratory investigations, specifically **[[Liver Function Tests]]** (LFTs), are pivotal in distinguishing **hepatic jaundice** from hemolytic or obstructive types.

**1. Serum Bilirubin and Van den Bergh Reaction**
*   **Serum Bilirubin:** Both **conjugated bilirubin** (direct) and **unconjugated bilirubin** (indirect) are elevated. 
*   **Van den Bergh reaction:** Shows a **biphasic reaction**. The serum produces a purple color immediately (due to the presence of conjugated bilirubin) and the color intensifies upon the addition of alcohol (due to the presence of unconjugated bilirubin).

**2. Urine Findings**
*   **Urine Bilirubin:** **Positive**. Because **conjugated bilirubin** is water-soluble, the excess regurgitated into the blood readily passes through the **glomerulus** and is excreted in the urine, giving it a dark color. This is typically tested via **Fouchet's test**.
*   **Urine Urobilinogen:** **Variable**. 
    *   *Early phase:* It may be normal or elevated because the damaged liver fails to effectively re-uptake and re-excrete the **urobilinogen** participating in the **[[enterohepatic circulation]]**. 
    *   *Later/Obstructive phase:* As intrahepatic swelling severely restricts bile flow into the intestines, less bilirubin reaches the gut to be converted into **urobilinogen**. Consequently, urine urobilinogen levels decrease or disappear.

**3. Fecal Findings**
*   **Fecal Stercobilinogen:** Decreased. Reduced bile flow into the gut results in decreased bacterial conversion of bilirubin to **stercobilinogen**, causing the feces to appear pale or clay-colored. 

**4. Serum Enzymes (Markers of Hepatocellular Injury)**
*   **[[Alanine transaminase|Alanine aminotransferase]] (ALT / SGPT)** and **[[Aspartate transaminase|Aspartate aminotransferase]] (AST / SGOT):** These are markedly elevated (often between 500 to 1500 IU/L) due to the rupture and necrosis of **hepatocytes** releasing intracellular enzymes into the blood. ALT is typically higher than AST (ALT > AST) in acute viral hepatitis. *(Note: In **[[alcoholic liver disease]]**, the AST/ALT ratio is typically > 2).*
*   **[[Alkaline phosphatase]] (ALP):** Marginal or mild elevation (usually normal or slightly elevated, unlike in obstructive jaundice where it is markedly high).

#### Differential Diagnosis Table

| Parameter | Hemolytic Jaundice | Hepatic Jaundice | Obstructive Jaundice |
| :--- | :--- | :--- | :--- |
| **Elevated Bilirubin Type** | **Unconjugated bilirubin** | **Both conjugated & unconjugated** | **Conjugated bilirubin** |
| **Van den Bergh reaction** | Indirect positive | **Biphasic** | Direct positive |
| **Urine Bilirubin** | Absent (Acholuric) | **Present** (Choluric) | Present (Choluric) |
| **Urine Urobilinogen** | Markedly Increased | **Decreased / Variable** | Absent |
| **Fecal Stercobilinogen** | Markedly Increased (Dark feces) | **Decreased** (Pale feces) | Absent (Clay-colored feces) |
| **Transaminases (ALT/AST)** | Normal | **Markedly Increased (+++)** | Normal or slightly increased |
| **Alkaline phosphatase (ALP)**| Normal | **Marginally Increased (+)** | Markedly Increased (+++) |

> **Easy Mnemonic for Hepatic Jaundice:**
> Remember **"BAD LIVER"**
> **B**iphasic Van den Bergh reaction
> **A**LT and AST markedly elevated
> **D**ark urine (conjugated bilirubin present)
> **L**oss of appetite (**anorexia**)
> **I**ntrahepatic micro-obstruction
> **V**iral hepatitis (most common cause)
> **E**levated conjugated & unconjugated bilirubin
> **R**educed **stercobilinogen** (pale stools)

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
