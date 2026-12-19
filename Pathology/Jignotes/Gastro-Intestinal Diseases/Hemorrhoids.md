---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 621
---

# Hemorrhoids

### Definition and Pathophysiology

Hemorrhoids (or haemorrhoids) are tortuous, dilated vascular structures resulting from the varicosity of the rectal veins. 

*   **Mechanism of Formation**: They primarily develop as a consequence of [[portal hypertension]], where elevated pressure in the portal venous system forces blood to seek alternative pathways to return to the systemic circulation. 
*   **Vascular Anatomy**: This increased pressure leads to the opening of [[portosystemic shunts]] (collateral channels) in the rectum. Specifically, these collaterals develop between the superior haemorrhoidal veins (which drain into the portal system) and the middle haemorrhoidal veins and inferior haemorrhoidal veins (which drain into the systemic caval system).

> [!warning] Diagram Alert
> line drawing showing the vascular anatomy of the rectum with engorged portosystemic anastomoses between the superior middle and inferior hemorrhoidal veins

### Etiology

The primary driving force for the development of secondary hemorrhoids in the context of gastrointestinal and hepatic pathology is an obstructed portal blood flow.
*   **[[Primary Biliary Cirrhosis|Liver Cirrhosis]]**: The most frequent underlying cause, where widespread bridging fibrous septae and regenerating nodules severely distort the hepatic vasculature, increasing resistance to portal flow.
*   **Other Causes of Portal Hypertension**: Including portal vein thrombosis, [[hepatic vein thrombosis]] ([[Budd-Chiari syndrome]]), and severe [[right-sided heart failure]] leading to chronic passive congestion.

### Clinical Manifestations and Complications

While hemorrhoids are often asymptomatic or cause mild local discomfort, they can lead to several significant clinical complications:

*   **Lower Gastrointestinal Bleeding**: Patients frequently present with painless rectal bleeding or blood streaking on the stool. 
*   **Iron Deficiency Anaemia**: Chronic, repetitive pathological blood loss from hemorrhoids is a classic cause of iron deficiency anaemia (IDA). This microcytic hypochromic anaemia clinically manifests as fatigue, pallor, and weakness.
*   **Portal Pyaemia and Hepatic Abscesses**: If hemorrhoids become infected, they can serve as a dangerous nidus for bacteria. Septic emboli from infected haemorrhoids can travel upward through the portal venous system—a condition known as portal pylephlebitis or portal pyaemia—ultimately lodging in the liver and causing pyogenic liver abscesses.

### Comparison of Major Portosystemic Shunts

In portal hypertension, blood is shunted to several specific anatomic sites. It is critical to differentiate the clinical severity of these varicosities.

| Shunt Location | Venous Anastomosis | Clinical Manifestation | Severity of Bleeding |
| :--- | :--- | :--- | :--- |
| **Gastroesophageal Junction** | Left gastric vein ↔ Azygos veins | [[Oesophageal Ulcers and Varicosities#Oesophageal Varices\|Oesophageal varices]] | **Severe / Life-threatening** (Massive haematemesis) |
| **Rectum** | Superior haemorrhoidal vein ↔ Middle/Inferior haemorrhoidal veins | Hemorrhoids | **Mild to Moderate** (Usually not immediately life-threatening; causes chronic iron deficiency anaemia) |
| **Paraumbilical Area** | Paraumbilical veins ↔ Epigastric veins of abdominal wall | Caput medusae | **Rarely bleeds** (Visible as radiating subcutaneous veins) |

### Easy Mnemonic for Consequences of Portal Hypertension
To remember the major clinical consequences and shunt locations of portal hypertension (where hemorrhoids play a key role), remember the word **SHUNT**:
*   **S** – [[Spleenomegaly and Hypersplenism#Splenomegaly|Splenomegaly]] (congestive)
*   **H** – **Hemorrhoids** (rectal portosystemic shunt)
*   **U** – Umbilical veins enlarged (Caput medusae)
*   **N** – Neurologic manifestations (Hepatic encephalopathy)
*   **T** – Tract varices (Oesophageal varices and gastric varices)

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
