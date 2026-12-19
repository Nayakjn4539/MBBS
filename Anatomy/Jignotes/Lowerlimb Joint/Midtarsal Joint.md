---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Joint
up: 931
---

# Midtarsal Joint

### Transverse Tarsal Joint (Midtarsal Joint)

The midtarsal joint, also clinically referred to as the transverse tarsal joint or Chopart's joint, is a functional joint line spanning across the foot that cleanly demarcates the hindfoot from the forefoot. Rather than being a single anatomical capsule, it is collectively formed by two distinct articulations placed in nearly the same transverse plane: the [[Calcaneocuboid joint]] and the Talonavicular joint. 

> [!warning] Diagram Alert
> bones of the foot highlighting the transverse tarsal joint line and its two component joints

#### Anatomical Components
Although they align in a similar plane, the two components of the midtarsal joint do not form a single functional unit and have entirely different axes of movement. Therefore, the transverse tarsal joint is often anatomically described as being made up of "1½ joints".

1. **Talonavicular Joint:**
   * This is the medial component of the midtarsal joint line.
   * It is anatomically the anterior portion of the larger talocalcaneonavicular joint complex.
   * The talocalcaneonavicular joint is structurally a ball-and-socket variety of synovial joint. 
2. **Calcaneocuboid Joint:**
   * This forms the lateral component of the midtarsal joint line.
   * It is a saddle variety of synovial joint.

#### Key Ligaments
The stability of the midtarsal joint relies heavily on a complex network of dorsal, plantar, and interosseous ligaments. 

| Ligament | Attachments & Features |
| :--- | :--- |
| **Bifurcate Ligament** | A Y-shaped band that stabilizes the joint from the dorsum. It splits into a calcaneonavicular part and a calcaneocuboid part. |
| **Plantar Calcaneonavicular (Spring) Ligament** | A broad, thick band connecting the sustentaculum tali to the navicular bone. It acts as a primary tie beam for the medial longitudinal arch and directly supports the head of the talus. |
| **Long Plantar Ligament** | Provides robust support to the lateral longitudinal arch, crossing the plantar aspect of the calcaneocuboid joint. |
| **Short Plantar Ligament** | Also known as the plantar calcaneocuboid ligament, it lies deep to the long plantar ligament, extending from the calcaneum to the cuboid. |

#### Movements
* The primary movements occurring at the midtarsal joint are Inversion and eversion of the foot.
* These movements do not occur in strict isolation; rather, the midtarsal joint assists and amplifies the primary inversion and eversion movements taking place at the subtalar (talocalcaneal) and talocalcaneonavicular joints. 
* *Functional Significance:* This coordinated mobility allows the foot to act as an adaptable platform, adjusting seamlessly to uneven ground during walking or running.

#### Clinical Anatomy
* **Deformities:** The midtarsal joint is a primary site of rigid structural deformity in congenital conditions such as Talipes equinovarus (club foot). In this condition, the foot is rigidly plantar-flexed at the ankle and severely inverted at the midtarsal joints.
* **Amputation Level:** It serves as a historical and clinical surgical margin, known as the line for Chopart's amputation, separating the midfoot from the hindfoot.

> **Mnemonic for Inversion & Eversion Joints:** 
> *“**T**o **T**wist the foot, use the **T**-Joints!”*
> **T** = **T**alocalcaneonavicular joint
> **T** = **T**ransverse **T**arsal joint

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
