---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Blood Supply
up: 631
---

# Coeliac Trunk

### Origin and Course
The coeliac trunk is the primary artery of the embryonic foregut and is the first unpaired ventral visceral branch of the [[Abdominal aorta]].
*   **Origin:** It arises from the front of the abdominal aorta, just inferior to the aortic hiatus of the diaphragm. 
*   **Vertebral Level:** It is located at the level of the lower border of the T12 vertebra or the intervertebral disc between T12 and L1.
*   **Length and Direction:** It is a short, thick trunk measuring approximately 1.25 to 3 cm in length. It passes almost horizontally, extending anteriorly and slightly to the right.
*   **Termination:** It ends by trifurcating into three main terminal branches: the left gastric, common hepatic, and splenic arteries.

> [!warning] Diagram Alert
> Flowchart showing the origin of the coeliac trunk from the abdominal aorta and its trifurcation into the left gastric, common hepatic, and splenic arteries

### Area of Distribution
The coeliac trunk supplies all the abdominal derivatives of the foregut. These include:
1.  The lower end of the oesophagus.
2.  The stomach.
3.  The upper part of the duodenum (up to the opening of the bile duct/major duodenal papilla).
4.  The liver and gallbladder.
5.  The spleen.
6.  The greater part of the pancreas.

### Relations of the Coeliac Trunk
The coeliac trunk is situated in a highly complex anatomical region and is intimately surrounded by the coeliac plexus of nerves.
*   **Anteriorly:** Related to the [[Lesser sac]] (omental bursa) and the lesser omentum.
*   **Posteriorly:** The abdominal aorta.
*   **To the Right:** The right crus of the diaphragm, the right coeliac ganglion, and the caudate process/lobe of the liver.
*   **To the Left:** The left crus of the diaphragm, the left coeliac ganglion, and the cardiac end of the stomach.
*   **Inferiorly:** The superior border of the body of the pancreas and the splenic vein.

### Branches of the Coeliac Trunk

**Mnemonic to remember the main branches:** **L**eft **H**and **S**ide
*   **L**eft gastric artery
*   **H**epatic artery (Common)
*   **S**plenic artery

| Artery | Characteristics and Course | Main Branches and Distribution |
| :--- | :--- | :--- |
| **Left Gastric Artery** | Smallest branch of the coeliac trunk. Runs upwards and to the left towards the cardiac end of the stomach, then enters the lesser omentum to run along the lesser curvature. | **Oesophageal branches:** Supply the lower part of the oesophagus. <br><br> **Gastric branches:** Supply both anterior and posterior surfaces of the stomach along the lesser curvature. Ends by anastomosing with the right gastric artery. |
| **Common Hepatic Artery** | Runs downwards, forwards, and to the right behind the lesser sac to reach the upper border of the first part of the duodenum. It then enters the lesser omentum. | **Gastroduodenal artery:** Supplies the stomach and first part of the duodenum. <br><br> **Proper hepatic artery:** Ascends in the free margin of the lesser omentum (anterior to the portal vein, left of the bile duct) and divides into right and left hepatic arteries at the Porta hepatis. |
| **Splenic Artery** | Largest branch. Runs a sinuous/tortuous course horizontally along the upper border of the pancreas to reach the hilum of the spleen. | **Pancreatic branches:** Numerous branches supplying the body and tail of the pancreas. <br><br> **Short gastric arteries:** 5-7 branches supplying the fundus of the stomach. <br><br> **Left gastroepiploic artery:** Supplies the stomach along the greater curvature and the greater omentum. <br><br> **Terminal branches:** 5-7 branches entering the spleen. |

*(Note: The right gastric artery often arises from the proper hepatic artery, and the cystic artery generally arises from the right hepatic artery)*.

### Anatomical Variations
The branching pattern of the coeliac trunk is subject to anatomical variation. Common variations include:
*   The left gastric artery arising separately from the abdominal aorta.
*   One or both inferior phrenic arteries originating directly from the coeliac trunk instead of the aorta.
*   The superior mesenteric artery arising in common with the coeliac trunk, forming a singular *coeliacomesenteric trunk*.

### Applied Anatomy
*   **Dunbar syndrome (Median Arcuate Ligament Syndrome):** In up to 25% of individuals, the median arcuate ligament of the diaphragm lies inferior to its normal position and crosses anterior to the coeliac trunk. During expiration, the concurrent movement of the aorta and the ligament compresses the coeliac trunk, causing visceral ischaemia. Patients classically present with postprandial (after-eating) abdominal pain, nausea, vomiting, and significant weight loss. Aneurysms may also develop in the pancreaticoduodenal arteries due to increased collateral flow.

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
