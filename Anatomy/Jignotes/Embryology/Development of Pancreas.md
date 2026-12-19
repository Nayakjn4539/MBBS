---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 231
---

# Development of Pancreas

The [[pancreas]] is a composite gland with both exocrine and endocrine functions. Its development begins during the 4th week of intrauterine life from the endodermal lining of the primitive gut tube. 

#### Developmental Primordia
The pancreas develops from two endodermal outgrowths arising at the junction of the foregut and the midgut (the future second part of the [[duodenum]]):
*   **Dorsal pancreatic bud**: Appears first (around the 4th week) and is larger. It grows dorsally into the layers of the dorsal mesogastrium (dorsal mesoduodenum).
*   **Ventral pancreatic bud**: Appears later and is smaller. It arises closely related to the hepatic bud (developing [[bile duct]]) and grows into the ventral mesogastrium.

#### Rotation and Fusion
The final positioning and formation of the adult pancreas rely heavily on the rotation of the [[stomach]] and the duodenum:
1.  **Initial Position**: Before rotation, the ventral pancreatic bud lies anteriorly, and the dorsal pancreatic bud lies posteriorly.
2.  **Rotation**: As the duodenum rotates 90 degrees to the right and becomes C-shaped, the ventral pancreatic bud and the bile duct shift dorsally and to the left. 
3.  **Alignment**: The ventral pancreatic bud comes to lie immediately inferior and posterior to the dorsal pancreatic bud.
4.  **Fusion**: During the 7th week of gestation, the parenchyma and the duct systems of the two buds fuse to form a single solid glandular mass.

> [!warning] Diagram Alert
> Stages of rotation and fusion of the dorsal and ventral pancreatic buds around the developing duodenum

#### Derivatives of the Pancreatic Buds
The fusion of the two buds gives rise to specific anatomical subdivisions of the adult pancreas:

| Embryological Structure | Adult Pancreatic Derivative |
| :--- | :--- |
| **Dorsal pancreatic bud** | Upper part of the head of pancreas, neck of pancreas, body of pancreas, and tail of pancreas. |
| **Ventral pancreatic bud** | Lower/inferior part of the head of pancreas and the uncinate process. |

*Mnemonic for Ventral Bud Derivatives:* **VUI** 
**V**entral = **U**ncinate process + **I**nferior part of the head.

#### Development of the Pancreatic Ducts
Initially, both buds have their own distinct ducts. Upon fusion of the parenchyma, their duct systems anastomose:
*   **Main pancreatic duct (of Wirsung)**: Formed by the union of the distal part of the dorsal pancreatic duct and the entire ventral pancreatic duct. It opens into the second part of the duodenum at the major duodenal papilla alongside the common bile duct.
*   **Accessory pancreatic duct (of Santorini)**: Formed by the proximal part of the dorsal pancreatic duct. It opens at the minor duodenal papilla, located about 2 cm proximal to the major papilla.

> [!warning] Diagram Alert
> Formation of the main and accessory pancreatic ducts from the dorsal and ventral endodermal buds

#### Histogenesis (Microscopic Development)
The pancreas differentiates into its exocrine and endocrine components from the common endodermal primordia, supported by surrounding mesenchyme.

*   **[[Exocrine pancreas]] (Serous acini)**: Develops from the proliferation and reorganization of endodermal cells at the terminal blind ends of the branching duct system. These clusters canalize to form the secretory [[pancreatic acini]].
*   **[[Endocrine pancreas]] ([[Islets of Langerhans]])**: Small groups of cells separate from the developing duct system and aggregate into isolated clusters. 
    *   [[Glucagon]]-secreting [[alpha cells]] appear by the 7th week.
    *   [[Insulin]]-secreting [[beta cells]] begin functioning by the 10th week.
*   **Connective Tissue**: The capsule, interlobular septa, and blood vessels are derived from the surrounding splanchnopleuric mesoderm.

#### Molecular Regulation
The development and specification of the pancreas are tightly regulated by molecular signaling:
*   **Fibroblast growth factor 2 (FGF2)**: Secreted by the cardiac mesoderm, it induces the formation of the ventral pancreatic bud.
*   **FGF2 and Activin**: Secreted by the [[notochord]], they repress *Sonic hedgehog (Shh)* expression in the gut endoderm, initiating the formation of the dorsal pancreatic bud.
*   **PAX4 and PAX6 Genes**: Essential for endocrine cell lineage specification. 
    *   Cells expressing both PAX4 and PAX6 differentiate into beta cells (insulin), [[delta cells]] (somatostatin), and PP cells (pancreatic polypeptide).
    *   Cells expressing only PAX6 differentiate into alpha cells (glucagon).

#### Congenital Anomalies of the Pancreas

| Congenital Anomaly | Embryological Basis | Clinical Features |
| :--- | :--- | :--- |
| **[[Annular pancreas]]** | Bifid ventral pancreatic bud migrates in opposite directions, forming a ring of pancreatic tissue that completely surrounds the duodenum. | Can cause complete or partial duodenal obstruction (often presents with bilious vomiting in neonates). |
| **[[Pancreas divisum]]** | Failure of fusion between the dorsal pancreatic duct and ventral pancreatic duct. | The majority of the gland drains via the smaller minor duodenal papilla, increasing the risk of recurrent [[acute pancreatitis]]. |
| **Accessory pancreatic tissue** | Ectopic migration of endodermal cells. | Pancreatic tissue found in the stomach, [[jejunum]], or [[Meckel's diverticulum]]; can cause ulceration or bleeding. |
| **Inversion of pancreatic ducts** | The main drainage of the pancreas occurs entirely via the accessory pancreatic duct through the minor duodenal papilla. | Often asymptomatic but can predispose to poor drainage and inflammation. |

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
