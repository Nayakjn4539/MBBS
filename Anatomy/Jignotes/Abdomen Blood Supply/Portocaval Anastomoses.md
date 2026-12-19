---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Blood Supply
up: 621
---

# Portocaval Anastomoses

### Portocaval (Portosystemic) Anastomoses

Portocaval anastomoses are specific anatomical sites in the body where the branches of the [[Portal vein]] communicate directly with the tributaries of the systemic venous system (Superior or [[Inferior vena cava]]). Under normal physiological conditions, the venous blood flow through these anastomotic channels is minimal. However, these communications form critical collateral circulation routes when the portal venous system is obstructed.

#### Clinical Significance: Portal Hypertension
*   **Normal Portal Pressure:** 5–15 mm Hg.
*   **Portal Hypertension:** Elevated pressure above 40 mm Hg. 
*   **Common Causes:** Cirrhosis of the liver (markedly obliterates the vascular bed), portal vein thrombosis, and Banti’s disease.
*   **Consequences:** Due to the absence of valves in the portal venous system, high pressure causes the blood to flow backward, forcing these narrow anastomotic channels to dilate massively, leading to **varices**. 

> [!warning] Diagram Alert
> Illustration showing the human torso with the portal venous system highlighted in one color, the systemic venous system in another, and the 5 major sites of portocaval anastomoses highlighted with distinct circles.

#### Major Sites of Portocaval Anastomoses

| Site of Anastomosis | Portal Venous Tributary | Systemic (Caval) Venous Tributary | Clinical Condition in Portal Hypertension |
| :--- | :--- | :--- | :--- |
| **Lower End of Esophagus** | Esophageal branches of the **left gastric vein** | Esophageal veins draining into the **azygos and hemiazygos veins** (drain to SVC) | [[Esophageal varices]]: extremely dangerous, their rupture leads to massive *haematemesis* (vomiting blood). |
| **Lower End of Rectum / Anal Canal** | **Superior rectal vein** (continuation of the inferior mesenteric vein) | **Middle and inferior rectal veins** (drain to internal iliac and internal pudendal veins) | [[Hemorrhoids]] (Internal piles): painless saccular dilations that cause profuse bleeding per rectum during defecation. |
| **Umbilicus** | **Paraumbilical veins** (running along the ligamentum teres/round ligament) | **Superior, inferior, and superficial epigastric veins** (drain to SVC and IVC) | Caput medusae: dilated, tortuous veins radiating from the umbilicus like the head of Medusa. |
| **Posterior Abdominal Wall (Retroperitoneal)** | Twigs from the **splenic vein** and **colic veins** (ascending/descending colon) | **Left renal vein**, **lumbar veins**, and posterior intercostal veins | Retroperitoneal varices (usually asymptomatic and detected incidentally on imaging). |
| **Bare Area of Liver** | **Portal radicles** within the liver parenchyma | **Diaphragmatic (phrenic) veins** | Diaphragmatic varices (clinically silent). |

*(Note: Minor anastomoses also exist at the falciform ligament and occasionally via a patent ductus venosus connecting the left branch of the portal vein directly to the inferior vena cava.)*

#### Applied Anatomy and Surgical Interventions
When the portocaval anastomoses cannot adequately decompress the extreme portal venous pressure, surgical or radiological interventions are required to artificially create shunts to bypass the liver and prevent life-threatening bleeding:
1.  **Transjugular Intrahepatic Portosystemic Shunt (TIPS):** A modern interventional radiological procedure where a balloon catheter is introduced from the internal jugular vein $\rightarrow$ SVC $\rightarrow$ IVC $\rightarrow$ Hepatic veins $\rightarrow$ liver parenchyma, placing a stent to artificially connect a hepatic vein directly to a branch of the portal vein.
2.  **Surgical Shunts:** Open surgical procedures historically performed to lower portal pressure:
    *   *Portacaval shunt:* Portal vein directly anastomosed to the IVC.
    *   *Splenorenal shunt:* Splenic vein anastomosed to the left renal vein (often accompanied by splenectomy).

#### Mnemonic for Sites of Anastomosis
To remember the key clinical sites where portocaval anastomoses cause visible or symptomatic varices: **C U R E**
*   **C** = **C**olon (Retroperitoneal/Colic veins)
*   **U** = **U**mbilicus (Caput medusae)
*   **R** = **R**ectum (Hemorrhoids)
*   **E** = **E**sophagus (Esophageal varices)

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
