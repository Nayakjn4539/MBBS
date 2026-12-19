---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 571
---

# Esophageal Varices

### Definition
Esophageal varices are abnormally dilated, tortuous, and engorged submucosal veins predominantly located in the lower esophagus. They represent a major and potentially life-threatening complication of [[portal hypertension]].

### Etiopathogenesis
The development of esophageal varices is fundamentally tied to the alterations in venous hemodynamics caused by increased pressure within the portal venous system. 

*   **Normal Venous Drainage:** The distal esophageal vein normally drains systemic venous blood into the portal vein via the left gastric vein.
*   **Pathologic Shunting:** In the setting of portal hypertension, the elevated pressure causes blood to back up from the left gastric vein into the esophageal venous plexus. The thin-walled submucosal veins dilate under this high pressure to act as a portosystemic shunt, leading to the formation of varices.

> [!warning] Diagram Alert
> Flowchart demonstrating the venous backflow from the portal vein through the left gastric vein into the lower esophageal submucosal veins during portal hypertension

#### Major Causes of Portal Hypertension Leading to Varices:
1.  **[[Primary Biliary Cirrhosis|Liver Cirrhosis]]:** The single most common cause worldwide. Fibrosis and regenerative nodules structurally compress the intrahepatic portal circulation.
2.  **Portal Vein Obstruction:** Thrombosis or external compression of the portal vein.
3.  **[[Hepatic Vein Thrombosis]]:** Also known as [[Budd-Chiari syndrome]].
4.  **Hepatosplenic Schistosomiasis:** Infection by *[[Schistosoma mansoni]]* or *[[Schistosoma japonicum]]* causes granulomatous inflammation and classic **pipe-stem fibrosis** in the liver, obstructing portal venous flow.

### Clinical Features and Complications
Patients with esophageal varices are typically asymptomatic until the critical moment of vessel rupture. 

*   **Painless Hematemesis:** The classic and most alarming clinical presentation. Patients suddenly vomit large amounts of bright red blood.
*   **Melena:** Digested blood passing through the GI tract can present as black, tarry stools.
*   **Upper Gastrointestinal Hemorrhage:** Rupture can lead to massive, often fatal bleeding. It is the most common cause of death in patients with severe liver cirrhosis.

### Morphological Features

| Feature | Description |
| :--- | :--- |
| **Gross Appearance** | Endoscopically or at autopsy, they appear as tortuous, dilated, and blue-purple enlarged veins protruding into the mucosal lumen along the longitudinal axis of the lower esophagus and gastroesophageal junction. |
| **Microscopic Appearance** | Markedly dilated submucosal veins causing elevation of the overlying mucosa. The overlying squamous epithelium is often thinned, eroded, or ulcerated, predisposing the vessel to rupture. Associated inflammatory infiltrate may be present if there is superimposed [[esophagitis]]. |

### Mnemonic for Esophageal Varices
To easily remember the key features and complications, use the mnemonic **V-A-R-I-C-E-S**:

*   **V** - **V**omiting blood ([[Hematemesis]]) 
*   **A** - **A**symptomatic (until they rupture)
*   **R** - **R**upture risk is life-threatening
*   **I** - **I**ncreased portal pressure (Portal hypertension)
*   **C** - **C**irrhosis (most common underlying cause)
*   **E** - **E**ngorged submucosal veins
*   **S** - **S**chistosomiasis (parasitic cause of pipe-stem fibrosis)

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
