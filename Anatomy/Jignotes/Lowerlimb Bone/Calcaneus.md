---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Bone
up: 801
---

# Calcaneus

### Calcaneus (Heel Bone)

The calcaneus is the largest of the tarsal bones and forms the prominent bony structure of the heel. It acts as a short lever for the calf muscles attached to its posterior surface and bears the brunt of the body's weight when standing and walking. 

> [!warning] Diagram Alert
> 3D views of the calcaneus (superior, inferior, medial, and lateral aspects) illustrating its 6 surfaces, the sustentaculum tali, and the articular facets

#### Side Determination
To determine the anatomical side of the calcaneus, hold the bone anteroposteriorly keeping the following features in mind,:
*   **Anterior Surface:** Smallest surface, bears a concavoconvex articular facet for the cuboid bone.
*   **Posterior Surface:** Large and rough. 
*   **Dorsal (Superior) Surface:** Bears a large convex articular surface in its middle for the talus.
*   **Plantar (Inferior) Surface:** Rough and triangular.
*   **Lateral Surface:** Flat and almost subcutaneous.
*   **Medial Surface:** Deeply concave from above downwards.

#### Features and Articulations
The calcaneus is roughly cuboidal in shape, presenting six distinct surfaces:

**1. Anterior Surface**
*   The smallest surface of the bone.
*   Covered entirely by a sloping, concavoconvex articular facet that articulates with the cuboid bone.

**2. Posterior Surface**
*   Divided horizontally into three distinct areas:
    *   **Upper Area:** Smooth and covered by a bursa.
    *   **Middle Area:** Rough, providing insertion for the thick tendocalcaneus (Achilles tendon) and plantaris muscle.
    *   **Lower Area:** Rough, covered by the dense fibrofatty tissue of the heel pad which supports body weight while standing.

**3. Superior (Dorsal) Surface**
*   Divisible into three areas:
    *   **Posterior Third:** Rough and concavoconvex, supporting the fibroadipose tissue (Kager's fat pad) located between the tendocalcaneus and the ankle joint.
    *   **Middle Third:** Carries the large, oval, and convex posterior talar facet.
    *   **Anterior Third:** Partly articular. Distal to the posterior facet is a rough depression called the **calcaneal sulcus**. This groove, along with a similar groove on the talus, forms the cone-shaped tunnel known as the sinus tarsi. Distal and medial to this groove is an elongated articular area over the sustentaculum tali, which is often divided into middle and anterior talar facets.

**4. Inferior (Plantar) Surface**
*   Rough and marked by a V-shaped ridge that terminates posteriorly in two tubercles:
    *   **Medial Tubercle:** Large and prominent.
    *   **Lateral Tubercle:** Smaller.
*   Anteriorly, there is a prominent **anterior tubercle**, with a rough V-shaped area situated between it and the posterior tubercles.

**5. Lateral Surface**
*   Relatively flat and features a small elevation in its anterior part called the **peroneal trochlea** (or fibular trochlea). 
*   Grooves are present above and below this trochlea for the tendons of the peroneus brevis and peroneus longus muscles, respectively.

**6. Medial Surface**
*   Deeply concave, accommodating nerves and vessels entering the sole.
*   Features a horizontal, shelf-like bony projection called the sustentaculum tali that projects medially from its anterosuperior border.
*   The upper surface of the sustentaculum tali assists in the formation of the talocalcaneonavicular joint.
*   The inferior surface of the sustentaculum tali is grooved for the passage of the flexor hallucis longus tendon.

#### Muscular and Ligamentous Attachments

| Surface | Muscle / Ligament | Type of Attachment |
| :--- | :--- | :--- |
| **Posterior Surface** | tendocalcaneus (Achilles tendon) & Plantaris (Middle area) | Insertion |
| **Superior (Dorsal) Surface** | Extensor digitorum brevis (Anterior non-articular part) | Origin |
| | Inferior extensor retinaculum (Stem) & Bifurcate ligament (Stem) | Attachment |
| | Interosseous talocalcanean ligament & Cervical ligament (Sulcus calcanei) | Attachment |
| **Inferior (Plantar) Surface** | Abductor hallucis, Flexor digitorum brevis & [[plantar aponeurosis]] (Medial tubercle) | Origin / Attachment |
| | Abductor digiti minimi (Lateral tubercle) | Origin |
| | Short plantar ligament (Anterior tubercle) | Attachment |
| | Long plantar ligament (Rough area between the tubercles) | Attachment |
| **Lateral Surface** | Inferior peroneal retinaculum (Peroneal trochlea) | Attachment |
| | Calcaneofibular ligament (Posterosuperior to peroneal trochlea) | Attachment |
| **Medial Surface** | Flexor digitorum accessorius - Medial head (Area below groove for flexor hallucis longus) | Origin |
| | Spring ligament, Deltoid ligament (Tibiocalcanean part) & Medial talocalcanean ligament (Margins of sustentaculum tali) | Attachment |

#### Ossification
The calcaneus typically ossifies from two centers:
*   **Primary Center:** Appears during the 3rd to 4th month of intrauterine life.
*   **Secondary Center:** Appears between the 6th and 8th years of life to form a scale-like epiphysis on the posterior surface. This epiphysis fuses with the rest of the bone between the 14th and 16th years.

#### Clinical Anatomy
*   **Calcaneal Fractures:** Fractures of the calcaneus typically result from a severe axial load, such as a fall from a height directly onto the heels.
*   **Sustentaculum Tali Fracture:** This specific bony projection may be fractured during forced inversion injuries of the foot.
*   **Calcaneal Spur:** An abnormal bony projection (spur) can develop on the calcaneal tuberosity. This is often associated with plantar fasciitis and causes significant heel pain.
*   **Sever's Disease (Calcaneal Apophysitis):** A self-limiting inflammatory condition of the calcaneal apophysis. It is commonly seen in growing child athletes, more frequently in boys, and presents as localized pain at the posterior heel.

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
