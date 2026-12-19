---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 222
---

# Development of Duodenum

### Embryological Origins of the Duodenum

The [[duodenum]] is a unique segment of the gastrointestinal tract due to its dual embryological derivation from two distinct embryonic gut tube divisions. 

*   **Epithelial lining and mucosal glands:** Derived entirely from endoderm.
*   **Muscularis externa, connective tissue, and visceral peritoneum:** Derived from the surrounding splanchnic mesoderm.
*   **Proximal Origin:** The superior (first) part and the upper half of the descending (second) part of the duodenum develop from the caudal portion of the foregut.
*   **Distal Origin:** The lower half of the descending (second) part, along with the horizontal (third) and ascending (fourth) parts, develop from the most proximal portion of the midgut.

The precise anatomical landmark dividing these two embryological territories is the major duodenal papilla (or the opening of the [[bile duct]]) situated in the second part of the duodenum.

### Rotation and Positional Changes

The morphological changes of the duodenum are intrinsically tied to the rapid growth and rotation of the [[stomach]].

1.  **Initial Loop Formation:** Initially, the developing duodenum forms a C-shaped loop that projects ventrally and is suspended from the posterior abdominal wall by a mesentery known as the dorsal mesoduodenum. Its cranial-most part is also attached anteriorly by the ventral mesoduodenum.
2.  **Rotation:** As the stomach rotates 90 degrees clockwise along its longitudinal axis, the C-shaped duodenal loop is pulled and "falls" to the right side of the abdominal cavity.
3.  **Retroperitoneal Fixation:** Once it swings to the right and rests against the posterior abdominal wall, the dorsal mesoduodenum fuses with the parietal peritoneum. Due to this local adherence and subsequent absorption of the mesentery, almost the entire duodenum becomes a fixed, retroperitoneal organ (sessile). 
4.  **The Exception:** A short initial segment of the first part of the duodenum (adjacent to the pylorus) retains its mesentery. It remains intraperitoneal and mobile, which is visualized on contrast radiographs as the duodenal cap.

> [!warning] Diagram Alert
> sequential stages illustrating the clockwise rotation of the stomach and the resulting shift of the duodenal loop to the right side ending with the fusion of the dorsal mesoduodenum to the posterior abdominal wall

### Migration of Associated Glandular Ducts

At the critical junction between the foregut and midgut, the hepatic diverticulum (liver bud) and the ventral pancreatic bud arise from the ventral surface of the duodenum. 
*   Due to the differential growth of the duodenal wall and its rotation, the attachments of the bile duct and the ventral pancreatic duct migrate posteriorly.
*   Ultimately, they reach the posteromedial aspect of the descending duodenum, where they empty their contents.

### Arterial Supply

The dual embryological origin of the duodenum dictates its dual arterial supply, providing a classic example of vascular patterns following embryological derivatives. 

| Embryological Source | Arterial Supply | Specific Branch |
| :--- | :--- | :--- |
| **Foregut** (Proximal to major papilla) | Branches of the celiac artery | Superior pancreaticoduodenal artery |
| **Midgut** (Distal to major papilla) | Branches of the [[superior mesenteric artery]] | Inferior pancreaticoduodenal artery |

*Note: The celiac artery is the artery of the foregut, and the superior mesenteric artery is the artery of the midgut.*

> **Mnemonic for Duodenal Blood Supply:**
> *"**F**irst comes **C**eliac, **M**id comes **S**econd"*
> **F**oregut gets the **C**eliac trunk; **M**idgut gets the **S**uperior mesenteric artery.

### Congenital Anomalies of the Duodenum

Understanding the embryology of the duodenum is crucial for diagnosing various congenital gastrointestinal pathologies.

*   **Duodenal atresia and Duodenal stenosis:** During early development, the epithelial lining proliferates and temporarily occludes the duodenal lumen. Failure of normal recanalization (vacuolation) leads to either complete occlusion (duodenal atresia) or narrowing (duodenal stenosis). This most frequently occurs in the second part of the duodenum, near the opening of the bile duct.
*   **[[Annular pancreas]]:** An anomaly caused by the abnormal migration or splitting of the ventral pancreatic bud. The pancreatic tissue completely encircles the second part of the duodenum, acting like a constricting ring that can cause severe neonatal duodenal obstruction.
*   **Compression by vessels:** The horizontal (third) part of the duodenum can be compressed anteriorly by the superior mesenteric artery, especially if the angle between the artery and the aorta is abnormally acute (Superior Mesenteric Artery Syndrome).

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
