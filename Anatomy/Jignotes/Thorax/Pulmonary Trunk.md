---
status: pending
tags: []
subject: Anatomy
topic: Thorax
up: 469
---

# Pulmonary Trunk

### Anatomy and Course of the Pulmonary Trunk

The pulmonary trunk is a wide arterial vessel that carries deoxygenated blood from the heart to the lungs. 
*   **Origin**: It begins at the summit of the infundibulum of right ventricle.
*   **Course**: It runs upwards and to the left, initially overlying the beginning of the [[ascending aorta]]. 
*   **Pericardial Enclosure**: It is located entirely within the [[pericardium]]. Together with the ascending aorta, it is enclosed in a common sleeve of visceral pericardium (serous layer). The [[fibrous pericardium]] gradually blends and disappears into the adventitia of the [[pulmonary arteries]].
*   **Termination**: It divides into the right pulmonary artery and left pulmonary artery under the concavity of the aortic arch, precisely at the level of the sternal angle.

> [!warning] Diagram Alert
> anterior view of the heart showing the origin of the pulmonary trunk from the right ventricle and its bifurcation under the aortic arch

### Anatomical Relations

The relations of the pulmonary trunk are vital for surgical navigation in the [[mediastinum]].

| Aspect | Anatomical Structures |
| :--- | :--- |
| **Anterior** | Separated from the sternal end of the left second intercostal space and/or third costal cartilage by the pericardium, [[pleura]], [[left lung]], and the superior part of the transversus thoracis muscle. |
| **Posterior (Proximal)** | ascending aorta, [[left coronary artery]], and superiorly the [[left atrium]]. |
| **Lateral** | The atrial auricles and the proximal segments of the [[right coronary artery]] and left coronary artery flank its origin on either side. |
| **Superior / Right** | The tracheal bifurcation and subcarinal lymph nodes lie superior and to the right. The [[superficial cardiac plexus]] is situated between the bifurcation of the pulmonary trunk and the aortic arch. |

### The "Triple Relationship" with the Ascending Aorta
There is a highly specific, spiraling relationship between the pulmonary trunk and the ascending aorta as they ascend from the heart. 
*   **Close to the heart (Proximally)**: The pulmonary trunk lies *anterior* to the ascending aorta.
*   **At the upper border of the heart**: The pulmonary trunk lies to the *left* of the ascending aorta.
*   **Superiorly (Above the heart)**: The right pulmonary artery (its major branch) passes *posterior* to the ascending aorta.

> **Mnemonic:** To remember the position of the Pulmonary trunk relative to the Aorta from bottom to top: **A**lways **L**ook **P**osteriorly (**A**nterior -> **L**eft -> **P**osterior branch).

### Embryology and Development

*   **Origin**: Both the pulmonary trunk and the ascending aorta develop from a common embryological structure called the truncus arteriosus.
*   **Septation**: The truncus arteriosus undergoes division via the spiral aortopulmonary septum. The orientation of this spiral septum dictates that the lower end of the pulmonary trunk lies ventral (anterior) to the aorta, but as it ascends, it comes to lie on its left side.
*   **Muscle Origin**: The smooth muscles comprising the wall of the pulmonary trunk are developmentally derived from [[neural crest cells]].

### Surface Marking

*   The pulmonary valve (marking the origin of the trunk) is mapped on the surface of the chest by drawing a horizontal line 2.5 cm long.
*   This line is placed mainly along the upper border of the left third costal cartilage and partly over the adjoining margin of the [[sternum]].

### Clinical Anatomy

*   **Transverse Sinus of Pericardium**: The pulmonary trunk and ascending aorta form the anterior boundary of the transverse sinus of pericardium, while the [[superior vena cava]] forms the posterior boundary. During cardiac surgery, a surgeon can pass a finger or ligature through this sinus to easily ligate the [[aorta]] and pulmonary trunk.
*   **Transposition of the Great Vessels**: This is a congenital defect where the spiral aortopulmonary septum fails to spiral. As a result, the great vessels run parallel side-by-side. The pulmonary trunk mistakenly arises from the [[left ventricle]], and the aorta arises anteriorly from the [[right ventricle]], completely disrupting normal cardiopulmonary circulation.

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
