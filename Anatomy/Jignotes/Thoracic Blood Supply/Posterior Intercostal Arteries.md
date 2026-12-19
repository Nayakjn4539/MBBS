---
status: pending
tags: []
subject: Anatomy
topic: Thoracic Blood Supply
up: 480
---

# Posterior Intercostal Arteries

### Origin and Classification of Posterior Intercostal Arteries

The posterior intercostal arteries are the major blood vessels responsible for supplying the posterior and lateral aspects of the [[thoracic wall]]. There are 11 pairs of these arteries, corresponding to the 11 intercostal spaces. 

| Intercostal Space | Artery of Origin | Parent Vessel |
| :--- | :--- | :--- |
| **1st and 2nd** | Superior intercostal artery | [[Costocervical trunk]] (a branch of the second part of the subclavian artery). |
| **3rd to 11th** | Descending thoracic aorta | Arise directly from the posterior aspect of the [[thoracic aorta]]. |

*Note: The artery running below the 12th rib is termed the subcostal artery and also arises directly from the descending thoracic aorta.*

### Anatomical Asymmetry

Because the descending thoracic aorta is positioned slightly to the left of the midline, there is a distinct anatomical asymmetry between the right and left posterior intercostal arteries.

*   **Right Posterior Intercostal Arteries:** These are longer than their left counterparts. They cross the anterior aspect of the vertebral bodies and pass posterior to the [[oesophagus]], [[thoracic duct]], [[azygos vein]], and the parietal pleura covering the right lung.
*   **Left Posterior Intercostal Arteries:** These are shorter and pass posteriorly across the vertebral bodies, maintaining close contact with the parietal pleura covering the left lung. The first and second are crossed by the left superior intercostal vein, while the inferior ones are crossed by the [[hemiazygos vein]] and [[accessory hemiazygos vein]]. 
*   **Anterior Relations:** The [[sympathetic trunk]] and its ganglia lie anterior to all of the posterior intercostal arteries on both sides.

### Course and Relations within the Intercostal Space

*   Each artery crosses its corresponding intercostal space obliquely toward the angle of the rib above, continuing forwards within the costal groove.
*   Initially, the artery runs between the costal parietal pleura (and its associated endothoracic fascia) and the internal intercostal membrane.
*   At the angle of the rib, it pierces the membrane and travels between the internal intercostal muscle and the innermost intercostal muscle (intercostalis intimi).
*   Within the costal groove, the structures of the neurovascular bundle are arranged in a specific vertical order.

> **Mnemonic:** **VAN** (From superior to inferior within the costal groove)
> **V**ein (Posterior intercostal vein)
> **A**rtery (Posterior intercostal artery)
> **N**erve (Intercostal nerve)

> [!warning] Diagram Alert
> transverse section of thoracic wall showing the neurovascular bundle in the costal groove and the anastomoses of posterior and anterior intercostal arteries

### Termination

Each posterior intercostal artery courses anteriorly and terminates at the level of the costochondral junction. Here, it forms a direct anastomosis with the corresponding upper anterior intercostal artery (which arises from the [[internal thoracic artery]] in the upper six spaces, or the [[musculophrenic artery]] in the lower spaces).

### Branches of the Posterior Intercostal Arteries

As they course through the thoracic wall, the posterior intercostal arteries give off several important branches:

1.  **Dorsal branch:** Supplies the muscles and skin of the back. It also gives off a spinal branch that enters the vertebral canal to supply the [[spinal cord]] and vertebrae.
2.  **Collateral branch:** Arises near the angle of the rib and descends to the upper border of the lower rib. It runs forward to anastomose with the lower anterior intercostal artery of that space.
3.  **Muscular branches:** Supply the intercostal muscles, pectoral muscles, and the serratus anterior muscle.
4.  **Lateral cutaneous branch:** Accompanies the lateral cutaneous branch of the intercostal nerve to supply the overlying skin.
5.  **Mammary branches:** Arise from the arteries in the 2nd, 3rd, and 4th intercostal spaces to supply the mammary gland.
6.  **Right bronchial artery:** In most individuals, the right bronchial artery arises directly from the 3rd right posterior intercostal artery.

### Clinical Anatomy

*   **Thoracentesis (Pleural Tapping):** Because the neurovascular bundle (VAN) runs in the costal groove at the inferior border of the upper rib, needles or chest tubes must be inserted just above the superior border of the lower rib to avoid puncturing the posterior intercostal artery.
*   **Vascular Embolization:** In cases of severe blunt chest trauma leading to rib fractures and arterial bleeding, interventional radiologists can perform catheter embolization. A catheter is passed via the [[femoral artery]] into the thoracic aorta, and a microcatheter selectively enters the bleeding posterior intercostal artery to deploy metallic coils or glue, achieving hemostasis.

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
