---
status: pending
tags: []
subject: Anatomy
topic: Abdominal Organs
up: 656
---

# Ampulla of Vater

### Ampulla of Vater (Hepatopancreatic Ampulla)

**Definition and Formation**
The **Ampulla of Vater**, functionally known as the hepatopancreatic ampulla, is a small, dilated common channel formed by the confluence of the common bile duct and the main pancreatic duct (duct of Wirsung). It serves as the primary physiological conduit for biliary and pancreatic secretions to enter the gastrointestinal tract.

**Location and Relations**
*   **Anatomical Position:** Located within the wall of the descending (second) part of the duodenum.
*   **Opening:** It opens into the duodenal lumen at the summit of a mucosal elevation known as the major duodenal papilla.
*   **Precise Landmarks:** Situated on the posteromedial wall of the second part of the duodenum, approximately **8 to 10 cm distal to the pylorus**.
*   **Morphology:** It forms a **2 to 10 mm long common channel** (in a classic Y configuration) before exiting through a single orifice. The internal wall features intricate mucosal folds that can be viewed under electron microscopy.

> [!warning] Diagram Alert
> Illustration showing the junction of the common bile duct and main pancreatic duct forming the ampulla of Vater within the wall of the descending duodenum including the major duodenal papilla and surrounding sphincters

**Sphincter Complex (Sphincter of Oddi)**
The terminal parts of the converging ducts and the ampulla itself are surrounded by an intricate complex of smooth muscle rings collectively referred to as the [[sphincter of Oddi]]. This complex regulates the flow of bile and pancreatic juice and actively prevents the reflux of duodenal contents back into the ductal system.

| Sphincter Name | Location and Functional Significance |
| :--- | :--- |
| **Sphincter Choledochus (of Boyden)** | A strong muscular ring surrounding the terminal part of the bile duct *just before* its junction with the pancreatic duct. It maintains constant tone to keep the lower bile duct closed, allowing bile to accumulate and concentrate in the gallbladder. It relaxes upon the entry of food (especially a fatty meal) into the duodenum. |
| **Sphincter Pancreaticus** | Surrounds the terminal portion of the main pancreatic duct. It is less developed than the biliary sphincter and is not always anatomically present. |
| **Sphincter Ampullae (of Oddi)** | Surrounds the hepatopancreatic ampulla proper, providing final contractile control right at the papilla. |

**Innervation**
*   **Parasympathetic:** Branches of the *vagus nerves (CN X)* innervate the smooth muscle of the ampulla either directly or via the hepatic plexus, typically stimulating the relaxation of the sphincter and promoting the release of glandular secretions.
*   **Sympathetic:** Fibers arising from the thoracic splanchnic nerves relay through the coeliac and hepatic plexuses to provide inhibitory control, leading to sphincter contraction and halted flow.

**Embryological Significance**
The opening of the Ampulla of Vater serves as a crucial anatomical and developmental landmark in the gastrointestinal tract. It marks the precise embryological junction between the **foregut** and the **midgut**.
*   *Proximal to the ampulla:* Structures are foregut derivatives (primarily supplied by the coeliac trunk).
*   *Distal to the ampulla:* Structures are midgut derivatives (primarily supplied by the superior mesenteric artery).

**Clinical Anatomy**
*   **Gallstone Impaction:** Small gallstones migrating from the gallbladder can become trapped in the narrow terminal region of the ampulla. This obstructs the combined outflow of both bile and pancreatic enzymes, resulting in severe right upper quadrant pain, obstructive jaundice, and acute pancreatitis.
*   **Periampullary Carcinoma and "Double Duct Sign":** Tumors arising at or near the ampulla (periampullary carcinoma) or carcinoma of the head of the pancreas can compress the ampulla. On radiological imaging (such as ERCP or MRCP), this malignant obstruction causes upstream dilation of both the common bile duct and the main pancreatic duct simultaneously, presenting a classic radiological hallmark known as the *"double duct sign"*.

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
