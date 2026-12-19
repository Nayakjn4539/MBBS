---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Blood Supply
up: 626
---

# Superior Mesenteric Vein

**Overview**
The superior mesenteric vein is a major blood vessel of the abdominal cavity that serves as the primary venous drainage for the midgut derivatives. It collects deoxygenated, nutrient-rich blood from the small intestine, the appendix, the caecum, the ascending colon, and the transverse colon. 

**Origin and Formation**
*   **Beginning:** The vein originates in the right iliac fossa through the convergence of multiple tributaries draining the ileocaecal region. 
*   **Embryological Development:** During fetal development, the superior mesenteric vein is primarily formed from the right vitelline vein, specifically the portion lying below the dorsal vitelline anastomosis.

**Course and Relations**
*   **Ascent:** From its origin, it ascends through the abdominal cavity, traveling within the root of the mesentery of the small intestine.
*   **Relation to the Artery:** The vein consistently travels alongside the [[superior mesenteric artery]], lying strictly on the right side of the artery throughout its upward course.
*   **Anterior and Posterior Relations:** As it ascends, it crosses anterior to the third (horizontal) part of the duodenum and the uncinate process of the pancreas.

> [!warning] Diagram Alert
> course and relations of the superior mesenteric vein along with its union behind the neck of the pancreas

**Termination**
The superior mesenteric vein terminates posterior to the neck of pancreas. At this critical anatomical junction (typically at the level of the transpyloric plane or L1 vertebra), it unites with the [[splenic vein]] to form the hepatic portal vein. 

**Tributaries and Areas of Drainage**
The vein receives blood from structures that closely correspond to the branching pattern of the superior mesenteric artery, along with additional venous drainage from the stomach and pancreas. 

| Tributary | Area of Drainage |
| :--- | :--- |
| **Jejunal and Ileal veins** | Jejunum and ileum (small intestine). |
| **Ileocolic vein** | Terminal ileum, caecum, and the appendix (the appendicular vein usually joins the caecal vein to become the ileocolic vein). |
| **Right colic vein** | Ascending colon and hepatic flexure. |
| **Middle colic vein** | Right two-thirds of the transverse colon. |
| **Inferior pancreaticoduodenal vein** | Lower half of the head of the pancreas and descending duodenum. |
| **Right gastroepiploic vein** | Greater curvature of the stomach and the greater omentum. |

**Mnemonic for Superior Mesenteric Vein Tributaries**
To easily remember the major tributaries emptying into the superior mesenteric vein, use the funny phrase:
*"**J**ust **I**magine **M**y **R**ight **I**ndex **P**ointing **R**ight"*
*   **J**ust = **J**ejunal veins
*   **I**magine = **I**leal veins
*   **M**y = **M**iddle colic vein
*   **R**ight = **R**ight colic vein
*   **I**ndex = **I**leocolic vein
*   **P**ointing = **P**ancreaticoduodenal vein (Inferior)
*   **R**ight = **R**ight gastroepiploic vein

**Clinical Anatomy**
*   **Surgical Landmarks and Resection:** The location where the superior mesenteric vein passes anterior to the uncinate process and posterior to the neck of the pancreas is a vital landmark in pancreatic surgery, such as the Whipple procedure (pancreaticoduodenectomy). Surgeons must carefully separate the pancreatic neck from the underlying vein to avoid catastrophic bleeding.
*   **Portal Hypertension:** Because the superior mesenteric vein supplies approximately 60% of the blood flow to the hepatic portal system, conditions that increase portal venous pressure (like liver cirrhosis) will cause back-pressure into the superior mesenteric system. This leads to venous engorgement, bowel wall edema, and contributes to the opening of portosystemic anastomoses.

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
