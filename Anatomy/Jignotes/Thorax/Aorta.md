---
status: pending
tags: []
subject: Anatomy
topic: Thorax
up: 464
---

# Aorta

### Overview of the Thoracic Aorta

The Aorta is the largest elastic artery of the body, responsible for receiving oxygenated blood from the [[Left Ventricle]] and distributing it to all parts of the body except the lungs. Within the Thorax, the vessel is topographically divided into three continuous segments: the [[Ascending Aorta]], the Arch of the Aorta, and the Descending Thoracic Aorta.

> [!warning] Diagram Alert
> Line drawing showing the divisions of the thoracic aorta, its course through the mediastinum, and its major branches

### Ascending Aorta

The Ascending Aorta is the initial segment of the vessel, beginning at the aortic orifice of the Left Ventricle.

- **Course & Relations:** It ascends obliquely, passing upwards, forwards, and to the right. It is enclosed together with the [[Pulmonary Trunk]] in a common sleeve of [[serous pericardium]], lying anterior to the Transverse Sinus of Pericardium. The right pulmonary artery lies posterior to it.
- **Branches:** The base of the ascending aorta contains three Aortic Sinuses. It gives rise to two critical branches:
  - [[Right Coronary Artery]] arises from the anterior aortic sinus.
  - [[Left Coronary Artery]] arises from the left posterior aortic sinus.

### Arch of the Aorta

The Arch of the Aorta (or Aortic Arch) is situated in the [[Superior Mediastinum]], lying behind the lower half of the manubrium sterni.

- **Course:** It begins at the level of the Sternal Angle (the lower border of the T4 vertebra). It arches upwards, backwards, and to the left, crossing over the left principal bronchus and the bifurcation of the pulmonary trunk, and ends at the lower border of T4 where it becomes the descending thoracic aorta.
- **Development:** It develops from the left aortic sac, the left 4th aortic arch, and the left dorsal aorta.
- **Relations:** Crossed anteriorly/laterally by the Left Phrenic Nerve, the Left Vagus Nerve, the left superior intercostal vein, and various cardiac nerves.
- **Branches:**
  - _Mnemonic for the branches:_ **"Know your ABC'S"**
  - **A**ortic arch gives rise to:
  - **B** - Brachiocephalic trunk
  - **C** - Left Common Carotid Artery
  - **S** - Left Subclavian Artery

### Descending Thoracic Aorta

The Descending Thoracic Aorta continues from the arch in the [[Posterior Mediastinum]].

- **Course:** It begins on the left side of the lower border of the T4 vertebra, descends with a slight inclination to the right (approaching the midline), and terminates at the lower border of the T12 vertebra. Here, it passes through the Aortic Opening of Diaphragm to continue as the [[Abdominal Aorta]].
- **Relations:**
  - _Anteriorly:_ Root of left lung, [[pericardium]] and [[heart]], lower [[oesophagus]], and thoracoabdominal diaphragm.
  - _To the right:_ [[Azygos Vein]] and the [[Thoracic Duct]].
- **Branches:**

| Branch Name                            | Area of Distribution                                                                                        |
| :------------------------------------- | :---------------------------------------------------------------------------------------------------------- |
| **[[Posterior Intercostal Arteries]]** | Supply the 3rd to 11th intercostal spaces on both sides.                                                |
| **Subcostal Arteries**             | Supply the subcostal area.                                                                              |
| **[[Bronchial Arteries]]**             | Supply the lung tissue and [[bronchial tree]]; typically two arise on the left directly from the aorta. |
| **Esophageal Branches**            | Supply the middle third of the oesophagus.                                                              |
| **Mediastinal Branches**           | Supply the [[lymph nodes]] and areolar tissue in the posterior mediastinum.                         |
| **Superior Phrenic Arteries**      | Supply the superior surface of the thoracoabdominal diaphragm.                                          |

### Surface Marking

- **Ascending Aorta:** Marked by two parallel lines 2.5 cm apart, running upwards and to the right from the aortic orifice (level of the lower border of the left 3rd costal cartilage) to the right half of the sternal angle.
- **Arch of the Aorta:** Represented by a curved line beginning at the right end of the sternal angle, arching through the center of the manubrium, and ending at the sternal end of the left 2nd costal cartilage. Note that the beginning and end of the arch lie at the same horizontal level.
- **Descending Thoracic Aorta:** Marked by two parallel lines 2.5 cm apart, descending from the sternal end of the left 2nd costal cartilage to the median plane 2.5 cm above the [[transpyloric plane]].

### Clinical Anatomy

- **Aortic Aneurysm:** A localized pathological dilatation of the aorta. An aneurysm of the aortic arch may compress adjacent structures such as the left recurrent laryngeal nerve, leading to vocal cord paralysis and hoarseness (dysphonia). It can also compress the [[trachea]] or oesophagus, causing mediastinal syndrome characterized by dyspnoea and [[dysphagia]].
- **[[Aortic Dissection]]:** A condition where a longitudinal split occurs between the tunica intima and tunica media, creating a false lumen. It presents with acute, severe tearing chest or back pain. Dissections are clinically classified by the _Stanford system_ (Type A involves the ascending aorta; Type B involves the descending aorta distal to the left subclavian artery) and the _DeBakey system_ (Types I, II, IIIa, IIIb).
- **Aortic Knuckle:** On a posteroanterior (PA) chest radiograph, the arch of the aorta projects beyond the left margin of the mediastinal shadow, forming a prominence known as the aortic knuckle. It becomes notably prominent in old age.
- **[[Coarctation of Aorta]]:** A congenital narrowing of the aorta. This drives the development of extensive collateral circulation, clinically resulting in the enlargement and tortuosity of the internal mammary arteries and [[intercostal arteries]].
- **[[Patent Ductus Arteriosus]] (PDA):** Failure of the fetal ductus arteriosus to functionally close after birth. It shunts blood from the high-pressure aorta to the lower-pressure pulmonary trunk and is characterized clinically by a continuous "machine-like murmur" typically heard in the second left intercostal space.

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
