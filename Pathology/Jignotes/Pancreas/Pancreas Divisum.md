---
status: pending
tags: []
subject: Pathology
topic: Pancreas
up: 662
---

# Pancreas Divisum

*Please note that the specific details regarding Pancreas Divisum are not present in the provided sources. Therefore, the following comprehensive notes are drawn from external medical knowledge to fulfill your request. You may want to independently verify this information.*

### **Definition**
Pancreas divisum is the most common congenital anomaly of the [[exocrine pancreas]]. It occurs due to a developmental failure in the embryogenesis of the pancreatic ductal system, leading to anomalous drainage of pancreatic secretions. 

### **Embryology & Pathogenesis**
To understand the anomaly, one must understand normal pancreatic development:
*   **Normal Embryology:** The pancreas develops from two out-pouchings of the foregut endoderm: the ventral pancreatic bud and the dorsal pancreatic bud. During the 6th to 8th weeks of gestation, the two buds normally fuse. Their respective ducts anastomose to form the main pancreatic duct (also known as the duct of Wirsung), which drains the majority of the pancreas into the major duodenal papilla.
*   **Pathogenesis of Divisum:** In pancreas divisum, there is a complete or partial failure of fusion of the fetal duct systems of the dorsal and ventral primordia. 

> [!warning] Diagram Alert
> Embryological flowchart or anatomical drawing showing the failure of fusion between the dorsal and ventral pancreatic ducts, illustrating the predominant drainage of the dorsal pancreas through the minor papilla via the duct of Santorini.

### **Anatomical Consequences**
Because of the fusion failure, the normal drainage pattern is altered:

| Feature | Normal Pancreatic Anatomy | Pancreas Divisum |
| :--- | :--- | :--- |
| **Primary Drainage Duct** | Main pancreatic duct (duct of Wirsung) | Accessory pancreatic duct (duct of Santorini) |
| **Primary Drainage Site** | Major duodenal papilla (Ampulla of Vater) | Minor duodenal papilla |
| **Ventral Bud Drainage** | Fuses with dorsal duct, drains via major papilla | Drains only the uncinate process and part of the pancreatic head via the major papilla |
| **Dorsal Bud Drainage** | Fuses with ventral duct, drains via major papilla | Drains the bulk of the gland (body, tail, superior head) via the minor papilla |

*Mnemonic:* Remember **D**ivisum = **D**ivided ducts; **D**orsal duct drains the majority of the gland.

### **Clinical Features & Significance**
*   **Asymptomatic Majority:** The vast majority (over 95%) of individuals with pancreas divisum remain completely asymptomatic throughout their lives and the anomaly is discovered incidentally.
*   **Symptomatic Minority:** A small subset of patients may present with recurrent acute pancreatitis, [[chronic pancreatitis]], or chronic [[Chronic abdominal pain|abdominal pain]].
*   **Mechanism of Injury:** The proposed mechanism for [[Acute Pancreatitis|pancreatitis]] in these patients involves a "relative obstruction". The bulk of the [[pancreatic juice]] produced by the large dorsal pancreas must drain through the tiny orifice of the minor duodenal papilla. This bottleneck causes increased intraductal pressure, leading to inadequate drainage, stasis, and subsequent pancreatic inflammation.

### **Diagnosis**
*   **Magnetic Resonance Cholangiopancreatography (MRCP):** The non-invasive imaging modality of choice. It accurately visualizes the non-fused pancreatic ducts and evaluates for secondary pancreatic parenchymal changes.
*   **Endoscopic Retrograde Cholangiopancreatography (ERCP):** Historically the gold standard, but now generally reserved for therapeutic interventions rather than pure diagnosis due to the risk of inducing ERCP-induced pancreatitis. Cannulation of the minor papilla will outline the large dorsal ductal system extending into the tail.

### **Management**
*   **Asymptomatic Patients:** No treatment or routine surveillance is required.
*   **Symptomatic Patients:** 
    *   **Medical Management:** Standard therapy for pancreatitis (analgesics, enzyme supplementation, dietary modifications).
    *   **Endoscopic Intervention:** Endoscopic minor papilla sphincterotomy or stricture dilation with stent placement to enlarge the outflow tract and reduce intraductal pressure.
    *   **Surgical Intervention:** Reserved for refractory cases. Options include surgical sphincteroplasty or drainage procedures (e.g., Puestow procedure).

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
