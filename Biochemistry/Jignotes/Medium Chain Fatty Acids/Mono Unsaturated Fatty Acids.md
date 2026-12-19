---
status: pending
tags: []
subject: Biochemistry
topic: Medium Chain Fatty Acids
up: 437
---
# Mono Unsaturated Fatty Acids

### Medium Chain Fatty Acids (MCFA)

#### Definition and Biochemical Structure
*   **Definition:** [[Fatty acids]] containing between 8 to 14 carbon atoms in their hydrocarbon chain. 
*   **Important Examples:** 
    *   Capric acid (10 carbons).
    *   Lauric acid (12 carbons).
    *   Myristic acid (14 carbons).
*   **Dietary Sources:** Found abundantly in coconut oil and [[Human Milk Composition|human milk]]. Normal skin also has a thin layer of sebum with MCFA (like lauric acid) which prevents bacterial entry.

#### Digestion and Absorption
The digestion and absorption of Medium Chain Fatty Acids are remarkably different and much simpler than those of Long Chain Fatty Acids (LCFA).
*   **Hydrolysis:** They do not require prolonged digestion. Pancreatic lipase and [[bile salts]] are *not* necessary. Complete hydrolysis is catalyzed by a specific MCT-specific lipase.
*   **Direct Absorption:** They diffuse directly into the portal circulation. 
*   **No Re-esterification:** Unlike LCFA, they do not undergo re-esterification inside the intestinal mucosal cells ([[Absorption of Carbohydrates|enterocytes]]) and bypass incorporation into [[chylomicrons]] entirely.

> [!warning] Diagram Alert
> flowchart showing the direct absorption of medium chain fatty acids into the portal vein versus the incorporation of long chain fatty acids into chylomicrons and the lymphatic system

#### Metabolism and Utilization
*   **Rapid Oxidation:** MCFA are preferentially and rapidly oxidized by peripheral cells and the liver for immediate energy. 
*   **No Adipose Storage:** Because they are quickly metabolized, they are generally not deposited in adipose tissue.
*   **Carnitine-Independent:** They do not require the carnitine shuttle (via Carnitine palmitoyltransferase) for transport across the mitochondrial membrane. They can directly enter the [[mitochondria]] for [[beta-oxidation]]. 

#### Clinical Applications and Significance
*   **Malabsorption Syndromes:** Since MCFA do not require micelles or bile salts for absorption, they are highly valuable in the nutritional management of patients with steatorrhea, biliary obstruction, [[Crohn's disease]], and [[celiac disease]].
*   **Chyluria and Chylothorax:** Feeding MCFA is a targeted therapy because they bypass the lacteals and lymphatic vessels, preventing lipid accumulation in the lymph.
*   **Cardiovascular Impact:** MCFA have virtually no effect on the development of [[atherosclerosis]].

#### Comparison Table: MCFA vs. LCFA

| Feature | Medium Chain Fatty Acids (MCFA) | Long Chain Fatty Acids (LCFA) |
| :--- | :--- | :--- |
| **Examples** | Lauric acid, Capric acid | Palmitic acid, [[Stearic acid]] |
| **Digestion by Pancreatic Lipase** | Not necessary | Essential |
| **Requirement of Bile Salts** | Not necessary | Absolutely essential |
| **Intestinal Re-esterification** | None (Remain as [[Free fatty acids]]) | Highly re-esterified to form [[Triacylglycerols]] |
| **Absorption Route** | Directly into portal vein | Incorporated into chylomicrons via lymphatic system |
| **Mitochondrial Transport** | Independent of carnitine | Strictly dependent on carnitine |

**Mnemonic to remember MCFA properties:**
**MACRO bypasses:**
**M**icelles bypassed
**A**bsorbed directly (portal vein)
**C**arnitine bypassed (Mitochondria)
**R**e-esterification bypassed
**O**ff to the liver quickly!

***

### Mono Unsaturated Fatty Acids (MUFA)

#### Definition and Biochemical Structure
*   **Definition:** Fatty acids containing a single [[Lipid Chemistry|double bond]] within their hydrocarbon chain. 
*   **Isomerism:** Almost all naturally occurring MUFAs exist in the *cis* configuration, which introduces a "kink" or bend in the molecular structure, keeping them liquid at room temperature.

#### Important Examples and Sources
*   **Palmitoleic acid (16:1, ω7):** Present in human body fat and various vegetable oils.
*   **Oleic acid (18:1, ω9):** The most common fatty acid in natural fats; abundantly found in olive oil.
*   **Erucic acid (22:1, ω9):** Constituent of mustard oil and rapeseed oil.
*   **Nervonic acid (24:1, ω9):** Found in significant quantities in the brain lipids and [[sphingolipids]].

#### Health Benefits and Clinical Significance
MUFAs are widely celebrated for their cardioprotective properties, largely popularized by the cardiovascular benefits of the Mediterranean diet (which is highly enriched in olive oil).
*   **Lipid Profile Improvement:** When substituted for [[saturated fatty acids]] in the diet, MUFAs lower total plasma cholesterol and [[Lipid Metabolism And Transport/Cholesterol\|LDL cholesterol]] ("bad cholesterol").
*   **HDL Maintenance:** Unlike [[Lipid Chemistry\|polyunsaturated fatty acids]] (PUFA) which can lower HDL levels, MUFAs effectively maintain or even *increase* [[High Density Lipoprotein|HDL cholesterol]] ("good cholesterol") levels.
*   **Atherosclerosis Prevention:** By favorably altering the lipoprotein profile, they are strictly anti-atherogenic and reduce the overall risk of coronary heart disease (CHD).
*   **Recommended Intake:** The standard Acceptable Macronutrient Distribution Range (AMDR) for MUFA is generally recommended to be around 10–20% of total daily caloric intake.

#### Endogenous Synthesis (Desaturation)
*   **Location:** The synthesis of MUFAs from saturated fatty acids occurs in the [[endoplasmic reticulum]].
*   **Enzyme System:** Mediated by the **Δ9 desaturase** enzyme system (a monooxygenase). 
*   **Cofactors Required:** The reaction utilizes [[NADH]], molecular oxygen, and cytochrome b5. 
*   **Reaction Example:** The conversion of stearic acid (18:0) into oleic acid (18:1, Δ9).

**Mnemonic to remember MUFA benefits:**
**"O"** stands for **O**leic acid (found in **O**live oil), which is **O**utstanding for the heart because it lowers the "Loser" lipids (LDL) and keeps the "Hero" lipids (HDL) high!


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
