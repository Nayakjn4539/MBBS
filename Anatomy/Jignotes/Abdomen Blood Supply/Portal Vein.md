---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Blood Supply
up: 620
---

# Portal Vein

### General Features and Function
The portal vein is a large, valveless venous channel that collects nutrient-rich, deoxygenated blood from the abdominal part of the alimentary tract, gallbladder, pancreas, and spleen, and conveys it to the liver. Inside the liver, it breaks up into sinusoids, which are subsequently drained by the hepatic veins into the inferior vena cava (IVC). It supplies approximately **75% to 80%** of the total blood flow to the liver. 

### Formation
*   **Location:** Formed at the level of the **L1 vertebra** (transpyloric plane).
*   **Constituents:** It is formed by the union of the [[superior mesenteric vein]] and the [[splenic vein]].
*   **Topographic Relation:** The union occurs directly **posterior to the neck of the pancreas**.

### Course and Parts
The portal vein runs upwards and to the right, measuring approximately **8 cm in length**. Its course is divided into three distinct anatomical parts based on its relation to the first part of the duodenum.

| Part of Portal Vein | Description and Location |
| :--- | :--- |
| **Infraduodenal Part** | Lies below the 1st part of the duodenum. |
| **Retroduodenal Part** | Lies directly behind the 1st part of the duodenum. |
| **Supraduodenal Part** | Ascends within the right free margin of the [[lesser omentum]] (hepatoduodenal ligament) to reach the porta hepatis. |

### Relations
The anatomical relations of the portal vein vary according to its specific parts:

| Part | Anterior Relations | Posterior Relations |
| :--- | :--- | :--- |
| **Infraduodenal Part** | Neck of the pancreas | Inferior Vena Cava (IVC) |
| **Retroduodenal Part** | 1st part of duodenum, bile duct, gastroduodenal artery | Inferior Vena Cava (IVC) |
| **Supraduodenal Part** | Hepatic artery proper (medial), Bile duct (lateral) | Inferior Vena Cava (separated by the epiploic foramen) |

> [!warning] Diagram Alert
> Formation, course, and tributaries of the portal vein including its relations in the lesser omentum

### Termination
Reaching the right end of the porta hepatis, the portal vein terminates by dividing into two main branches:
1.  **Right Branch:** Shorter and wider. It receives the **cystic vein** before entering the right lobe of the liver.
2.  **Left Branch:** Longer and narrower. It supplies the left lobe, quadrate lobe, and caudate lobe. It is joined by the **paraumbilical veins** (running in the ligamentum teres) and the **ligamentum venosum** (remnant of the ductus venosus).

### Tributaries
The main tributaries draining directly into the portal venous system include:
*   **Right gastric vein** (drains the lesser curvature of the stomach)
*   **Left gastric vein** (drains the lesser curvature and lower esophagus)
*   **Superior pancreaticoduodenal vein** 
*   **Cystic vein** (drains into the right branch)
*   **Paraumbilical veins** (drain into the left branch)

*Mnemonic for tributaries of the Portal Vein trunk:* **P**lease **L**et **R**ight **S**tudents **P**ass 
(**P**araumbilical, **L**eft gastric, **R**ight gastric, **S**plenic, superior **P**ancreaticoduodenal)

### Streamline Flow (Hemodynamics)
Because the blood flow in the portal vein is slow and streamlined, blood from different tributaries does not mix completely:
*   Blood from the **superior mesenteric vein** (rich in nutrients from the small intestine) flows predominantly into the **right lobe** of the liver. *Clinical correlate: Toxic/infective substances (like amoebic abscesses) absorbed from the small intestine frequently affect the right lobe.*
*   Blood from the **splenic vein** and **inferior mesenteric vein** flows predominantly into the **left lobe** of the liver. 

### Embryological Development
The portal vein develops from the embryonic **vitelline veins** (omphalomesenteric veins) and their anastomoses around the developing duodenum:
*   *Infraduodenal part:* Develops from the left vitelline vein (distal to the dorsal anastomosis).
*   *Retroduodenal part:* Develops from the dorsal anastomosis between the two vitelline veins.
*   *Supraduodenal part:* Develops from the cranial part of the right vitelline vein.

### Portosystemic (Portocaval) Anastomoses
To bypass the liver in case of obstruction, the portal venous system communicates with the systemic venous system (caval system) at specific anatomical sites.

| Anatomical Site | Portal Tributary | Systemic Tributary | Clinical Condition (if dilated) |
| :--- | :--- | :--- | :--- |
| **Lower end of esophagus** | Left gastric vein (esophageal branches) | Azygos/Hemiazygos veins (esophageal branches) | Esophageal varices (can cause fatal hematemesis) |
| **Lower end of rectum / Anal canal** | Superior rectal vein | Middle and Inferior rectal veins | Internal Hemorrhoids (piles) |
| **Umbilicus** | Paraumbilical veins | Superior & Inferior epigastric veins | Caput medusae |
| **Posterior abdominal wall** | Splenic and colic veins | Left renal vein / Lumbar veins | Retroperitoneal varices |
| **Bare area of liver** | Portal radicles in the liver | Diaphragmatic veins | Asymptomatic |

### Clinical Anatomy
*   **Portal Hypertension:** Normal portal venous pressure is 5–15 mm Hg. When pressure exceeds 40 mm Hg (commonly due to liver cirrhosis or portal vein thrombosis), portal hypertension occurs. This leads to the opening of portosystemic anastomoses, resulting in severe complications like esophageal varices, hemorrhoids, caput medusae, and ascites.
*   **Transjugular Intrahepatic Portosystemic Shunt (TIPS):** A surgical/interventional procedure to relieve portal hypertension. A stent is placed through the liver parenchyma to directly connect a branch of the portal vein with a hepatic vein, shunting blood into the systemic circulation and reducing portal pressure.
*   **Pringle Maneuver:** During hepatic surgery, clamping the hepatoduodenal ligament (right free margin of the lesser omentum) compresses the portal vein and hepatic artery to control severe liver bleeding.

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
