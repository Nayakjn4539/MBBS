---
status: pending
tags: []
subject: Pathology
topic: Liver And Gall Bladder
up: 629
---

# Portal Hypertension

Portal Hypertension is a major clinical consequence of [[Chronic Liver Disease|Cirrhosis]] and other diffuse liver diseases, characterized by a pathological increase in portal venous pressure. It develops primarily due to the destruction and distortion of the hepatic vasculature by fibrosis, which obstructs normal portal blood flow. 

#### Etiological Classification of Portal Hypertension

The major causes of Portal Hypertension are broadly categorized based on the anatomical site of the obstruction into prehepatic, intrahepatic, and posthepatic causes.

| Category | Major Causes |
| :--- | :--- |
| **Prehepatic** | • Portal vein thrombosis<br>• Neoplastic obstruction of the portal vein<br>• [[Myelofibrosis]]<br>• Congenital absence of the portal vein |
| **Intrahepatic** | • Cirrhosis (most common)<br>• Metastatic tumours<br>• [[Budd-Chiari syndrome]]<br>• Hepatic veno-occlusive disease<br>• Diffuse granulomatous diseases<br>• Extensive fatty change<br>• [[Schistosomiasis]] (causing pipe-stem fibrosis) |
| **Posthepatic** | • Congestive [[heart failure]]<br>• Constrictive [[pericarditis]]<br>• Hepatic veno-occlusive disease<br>• Budd-Chiari syndrome |

*(Note: Certain entities like Budd-Chiari syndrome and hepatic veno-occlusive disease can be classified under both intrahepatic and posthepatic depending on the exact site of venous outflow obstruction).*

> [!warning] Diagram Alert
> Pathogenesis of portal hypertension in cirrhosis showing the distortion of normal hepatic architecture by fibrous septae, subsequent obstruction of portal blood flow, and the resulting major clinical consequences

#### Major Clinical Consequences and Sequelae

> **Mnemonic:** To easily remember the major sequelae of Portal Hypertension, just remember **"SAVE"**:
> *   **S** – **S**plenomegaly
> *   **A** – **A**scites
> *   **V** – **V**arices (Portosystemic shunts)
> *   **E** – **E**ncephalopathy 
> 
> *These four features represent the classic clinical presentation.*

**1. Ascites**
[[Ascites]] refers to the accumulation of an excessive volume of fluid within the peritoneal cavity. The fluid is generally a transudate with a specific gravity around 1.010 and a protein content below 3 gm/dl. Some cases may develop a serious complication known as spontaneous bacterial peritonitis, characterized by the spontaneous infection of the ascitic fluid. The pathogenesis of ascites is multifactorial, involving both systemic and local factors:
*   *Systemic Factors:* 
    *   **Hypoproteinaemia/Hypoalbuminaemia:** Reduced hepatic synthesis leads to decreased plasma oncotic pressure.
    *   **Hyperaldosteronism:** Reduced renal blood flow and impaired hepatic metabolism of aldosterone lead to increased [[aldosterone]] secretion.
    *   **Impaired renal excretion:** Excessive release of [[antidiuretic hormone]] and reduced renal blood flow lead to the retention of sodium and water.
*   *Local Factors:*
    *   **Increased portal pressure:** Contributes to the localization of fluid retention in the peritoneal cavity.
    *   **Increased hepatic lymph formation:** Obstruction of hepatic veins and increased intra-sinusoidal pressure stimulate excess hepatic lymph that oozes from the liver surface.

**2. Varices (Portosystemic Shunts / Collateral Channels)**
Due to the elevated portal venous pressure and obstruction within the portal circulation, blood attempts to bypass the liver to return to the heart via portosystemic collateral channels (varices). These shunts develop at sites where the systemic and portal circulations share capillary beds:
*   **Oesophageal varices:** Formed at the gastroesophageal junction, their rupture is the most important and life-threatening consequence, frequently manifesting as massive haematemesis and melena.
*   **Haemorrhoids:** Result from collaterals forming between the superior, middle, and inferior haemorrhoidal veins.
*   **Caput medusae:** Anastomoses along the paraumbilical plexus of veins create dilated subcutaneous veins radiating from the umbilicus, resembling the snake-haired head of Medusa.

**3. Splenomegaly**
Portal venous hypertension directly causes congestive enlargement of the spleen ([[Congestive splenomegaly]]). 
*   This is an important diagnostic sign of portal hypertension. 
*   The condition often leads to [[Spleenomegaly and Hypersplenism#Hypersplenism|hypersplenism]], which is characterized by the excessive removal and sequestration of blood elements, clinically manifesting as [[Drug Induced Thrombocytopenia|thrombocytopenia]] and leucopenia.

**4. Hepatic Encephalopathy**
Hepatic encephalopathy arises from a combination of severe hepatocellular insufficiency and the shunting of portal blood away from the liver. 
*   Because blood bypasses hepatic detoxification, toxic metabolites (such as [[ammonia]]) reach the brain.
*   It clinically presents with mental status changes, asterixis (flapping tremors), drowsiness, and eventually coma. 
*   Patients often exhibit **fetor hepaticus**, a characteristic musty breath odor resulting from mercaptans (formed by gastrointestinal bacterial action on methionine) passing directly into the systemic circulation and lungs due to portosystemic shunting.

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
