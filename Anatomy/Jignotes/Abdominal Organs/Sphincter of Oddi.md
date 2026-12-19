---
status: pending
tags: []
subject: Anatomy
topic: Abdominal Organs
up: 657
---

# Sphincter of Oddi

### Anatomy and Location
The **sphincter of Oddi** (also known as the *sphincter ampullae*) is a critical ring of smooth muscle situated at the termination of the common bile duct and the main pancreatic duct. 
* It is located in the wall of the descending (second) part of the [[duodenum]]. 
* It surrounds the hepatopancreatic ampulla (ampulla of Vater), which opens into the duodenal lumen at the summit of the major duodenal papilla.
* The sphincter derives its name from Ruggero Oddi (1845–1906), an Italian surgeon, although it was initially described by Glisson.

> [!warning] Diagram Alert
> anatomy of the sphincter of oddi complex showing the bile duct pancreatic duct and the three sphincters at the major duodenal papilla

### Components of the Sphincter Complex
The sphincter complex at the hepatopancreatic junction is not a single muscle but consists of three distinct anatomical and functional smooth muscle sphincters:

| Sphincter Name | Anatomical Location | Description |
| :--- | :--- | :--- |
| **Sphincter choledochus (Sphincter of Boyden)** | Terminal part of the bile duct | Always present; surrounds the bile duct just before its junction with the pancreatic duct. |
| **Sphincter pancreaticus** | Terminal part of the main pancreatic duct | Less developed and not always present; surrounds the pancreatic duct prior to the ampulla. |
| **Sphincter ampullae (Sphincter of Oddi)** | Hepatopancreatic ampulla | Surrounds the conjoined terminal region (ampulla of Vater) formed by both ducts. |

*Mnemonic to remember the components of the sphincter complex:*
**B**ig **P**onds **O**verflow 
* **B**oyden (Bile duct sphincter)
* **P**ancreaticus (Pancreatic duct sphincter)
* **O**ddi (Overall ampullary sphincter)

### Functional Significance
The primary role of the sphincter of Oddi complex is to regulate the flow of digestive juices and prevent duodenal reflux:
1. **Fasting State:** The sphincter of Boyden normally remains contracted and keeps the lower end of the bile duct closed. Because bile is continuously produced by the liver but cannot enter the duodenum, it backs up into the gallbladder where it is stored and highly concentrated.
2. **Digestive State:** When food, specifically a fatty meal, enters the duodenum, neurohormonal signals cause the sphincter complex to relax and open. This allows the concentrated bile and pancreatic enzymes to be poured into the duodenum to aid in digestion.

### Nerve Supply
The smooth muscle of the hepatopancreatic ampulla and its associated sphincters are under autonomic control:
* **Parasympathetic Innervation:** Provided by the vagus nerves (either directly or via the hepatic plexus), which generally stimulate sphincter relaxation and gallbladder contraction. 
* **Sympathetic Innervation:** Contributes to the autonomic regulation of the sphincter's basal resting tone.

### Clinical Anatomy
* **Gallstone Impaction:** Occasionally, small gallstones migrating from the gallbladder can pass through the biliary tree and become trapped in the narrow region of the sphincter of the ampulla. 
* **Obstructive Jaundice:** A stone impacted at the sphincter of Oddi obstructs the flow of bile into the duodenum, causing bile to back up into the bloodstream, which clinically presents as [[jaundice]]. This may also obstruct the pancreatic duct, potentially leading to acute pancreatitis.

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
