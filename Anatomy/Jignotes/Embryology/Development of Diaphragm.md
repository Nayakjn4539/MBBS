---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 239
---
# Development of Diaphragm

### Developmental Components of the Diaphragm

The thoracoabdominal diaphragm is a dome-shaped musculotendinous partition separating the thoracic cavity from the abdominal cavity. It is entirely of mesodermal origin and develops from four distinct embryonic structures.

| Embryological Source                  | Adult Derivative                                                                  |
| :------------------------------------ | :-------------------------------------------------------------------------------- |
| **Septum transversum**            | Central tendon of the diaphragm (unpaired anterior and median part)           |
| **Pleuroperitoneal membranes**    | Small peripheral/dorsolateral parts (paired)                                      |
| **Dorsal mesentery of esophagus** | Median dorsal portion containing the crura of diaphragm (right and left crus) |
| **Lateral body wall mesoderm**    | Large peripheral rim/costal part                                                  |

> [!warning] Diagram Alert
> Embryological components of the developing diaphragm showing the fusion of the septum transversum, pleuroperitoneal membranes, dorsal mesentery of the esophagus, and ingrowth of body wall mesoderm

### Process of Fusion and Formation

The formation of the definitive diaphragm is a complex process occurring mainly between the 4th and 12th weeks of intrauterine life (IUL):

- **4th Week**: The septum transversum (an unsplit part of [[intraembryonic mesoderm]]) initially lies in the cervical region opposite the C3-C5 somites. With the formation of the head fold, it migrates ventro-caudally to lie between the [[pericardial cavity]] and the yolk sac cavity.
- **6th Week**: The septum transversum expands and fuses with the pleuroperitoneal membranes and the dorsal mesentery of esophagus. This fusion successfully closes the pleuroperitoneal canals, partitioning the continuous [[intraembryonic coelom]] into separate thoracic and abdominal cavities.
- **9th to 12th Week**: The pleural cavities enlarge and burrow into the lateral body wall. This process strips off the innermost layer of the body wall mesoderm, contributing to the large peripheral muscular rim of the diaphragm and simultaneously forming the [[costodiaphragmatic recess]] of the pleura.

### Descent of the Diaphragm

During embryonic folding and growth, the diaphragm undergoes a dramatic relative "descent" from the cervical region to the lower thorax/upper abdomen:

1.  **Initial Position (4th week)**: Cervical segments C3–C5.
2.  **6th Week**: Descends to the thoracoabdominal junction opposite the T7–T12 vertebrae.
3.  **8th Week**: The dorsal part of the diaphragm reaches the level of the T12/L1 vertebrae.

- **Factors driving the descent**: Elongation of the embryonic neck, rapid descent of the [[heart]], and massive expansion of the pleural cavities.
- _Note on Nerve Supply_: Because the diaphragmatic myoblasts originate in the cervical region (C3, C4, C5), the [[phrenic nerve]] is dragged downwards during this descent, explaining its long course through the thorax to reach the diaphragm.

### Major Diaphragmatic Openings

The functional diaphragm contains three major apertures to allow the passage of vital structures between the thorax and abdomen.

**Mnemonic to remember the openings and their spinal levels:**

> **"I 8 eggs 10 at 12"**
>
> - **I 8**: [[Inferior Vena Cava]] (IVC) at **T8** (Central tendon)
> - **eggs 10**: Esophagus at **T10** (Right crus)
> - **at 12**: [[Aorta]] (and [[Thoracic duct]], [[Azygos vein]]) at **T12** (Aortic hiatus behind the median arcuate ligament)

### Clinical Anatomy and Congenital Anomalies

#### 1. Congenital Diaphragmatic Hernia (CDH)

A failure in the development or fusion of the embryological components results in gaps through which abdominal contents (stomach, intestines, liver, spleen) can herniate into the thoracic cavity.

- **Posterolateral Hernia (Hernia of Bochdalek)**:
  - _Pathogenesis_: Failure of closure of the pleuroperitoneal canal by the pleuroperitoneal membrane.
  - _Location_: Through the Foramen of Bochdalek (lumbocostal triangle).
  - _Clinical Features_: Much more common on the **left side** (as the liver plugs the right side early). The presence of abdominal viscera in the chest prevents normal lung development, leading to severe pulmonary hypoplasia and high neonatal mortality.
- **Retrosternal / Parasternal Hernia (Hernia of Morgagni)**:
  - _Pathogenesis_: An abnormally large gap between the sternal and costal attachments of the diaphragm.
  - _Location_: Through the Foramen of Morgagni (sternocostal triangles).
- **Posterior Hernia**: Occurs due to the failure of the development of the diaphragmatic crura.
- **Hiatal Hernia**: Can be a congenital rolling hernia or acquired sliding hernia through a lax esophageal hiatus.

#### 2. Congenital Eventration of the Diaphragm

- _Pathogenesis_: Failure of muscularization of the diaphragm. The mesodermal myoblasts fail to migrate completely, leaving the diaphragm abnormally thin and aponeurotic.
- _Clinical Features_: The weakened diaphragmatic leaf balloons/bulges upward into the thorax under the positive intra-abdominal pressure. It mimics a true hernia but the abdominal organs remain covered by a continuous (though thinned) sheet of diaphragmatic tissue.

#### 3. Accessory Diaphragm

- A rare developmental anomaly where a supernumerary sheet of fibromuscular tissue partially subdivides a lung (usually the right lung) into two parts.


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
