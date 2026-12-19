---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Bone
up: 793
---
# Femur
### Side Determination and Anatomical Position
The femur is the longest and strongest bone of the human body. It can be properly identified and placed in its anatomical position using the following criteria:
- **Side Determination:**
  - The upper end bears a rounded head that is always directed medially.
  - The shaft is distinctly convex forwards.
  - The lower end is widely expanded to form two large condyles.
- **Anatomical Position:**
  - The head faces upwards, medially, and slightly forwards.
  - The long axis of the shaft is directed obliquely downwards and medially so that the inferior articular surfaces of both condyles rest on the same horizontal plane.

> [!warning] Diagram Alert
> gross anatomy of the femur showing anterior and posterior views with borders, surfaces, and bony landmarks
![Parts of femur](https://i.pinimg.com/1200x/69/56/63/695663eb235c6c8b4f9d841975bb32fc.jpg)

---

### Gross Anatomy of the Femur
#### Upper End
The upper end comprises the head, neck, greater and lesser trochanters, intertrochanteric line, and intertrochanteric crest.
- **Head:** Forms more than half a sphere and articulates with the [[acetabulum]] of the hip bone to form the hip joint. A small roughened pit, the fovea, is situated just below and behind its center.
- **Neck:** Approximately 3.7 cm long, it connects the head to the shaft. It has flat anterior and convex posterior surfaces, along with upper and lower borders.
  - _Neck-Shaft Angle (Angle of Inclination):_ Usually about 125° in adults. It is wider in children (140°) and generally narrower in females.
  - The concavity of the neck-shaft angle is reinforced internally by a thickened buttress of compact bone known as the calcar femorale.
- **Greater Trochanter:** A large quadrangular prominence on the lateral aspect. It has an upper border (with an apex) and anterior, medial, and lateral surfaces. The medial surface presents a deep depression called the trochanteric fossa.
- **Lesser Trochanter:** A conical eminence projecting medially and backwards from the posteroinferior junction of the neck and shaft.
- **Intertrochanteric Line:** A prominent roughened ridge marking the anterior junction of the neck and shaft. It spirals downwards to become continuous with the spiral line.
- **Intertrochanteric Crest:** A smooth, rounded ridge marking the posterior junction of the neck and shaft. It features a rounded elevation near its middle called the quadrate tubercle.

#### Shaft
The shaft is somewhat cylindrical, narrowest in the middle, and expands broadly at its lower end.
- **Upper 1/3:** Has 4 borders (medial, lateral, linea aspera, and gluteal tuberosity) and 4 surfaces (anterior, medial, lateral, and posterior).
- **Middle 1/3:** Has 3 borders (medial, lateral, and posterior/linea aspera) and 3 surfaces (anterior, medial, and lateral).
- **Lower 1/3:** Has 4 borders (anterior, medial, lateral, and lateral supracondylar line) and 4 surfaces (anterior, medial, lateral, and popliteal). The popliteal surface forms the floor of the popliteal fossa.

#### Lower End
The expanded lower end forms the articular surfaces for the knee joint.
- **Condyles:** Two large condyles (medial and lateral) are united anteriorly (patellar surface) but separated posteriorly by a deep gap called the intercondylar fossa (notch).
- **Adductor Tubercle:** A distinct bony projection located on the uppermost part of the medial condyle.
![muscle attachments on the anterior and posterior aspects of the femur](https://www.instantanatomy.net/diagrams/leg023a.png)

---

### Important Muscular and Ligamentous Attachments

| Structure               | Attachments                                                                                                                                                                              |
| :---------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Greater Trochanter**  | Insertion for gluteus minimus (anterior surface), gluteus medius (lateral surface), piriformis, obturator internus, and gemelli. Obturator externus inserts into the trochanteric fossa. |
| **Lesser Trochanter**   | Insertion for the psoas major and iliacus (collectively forming the iliopsoas).                                                                                                          |
| **Quadrate Tubercle**   | Insertion for the quadratus femoris.                                                                                                                                                     |
| **Linea Aspera**        | Provides attachment to vastus medialis, vastus lateralis, adductor longus, adductor brevis, adductor magnus, and the short head of the biceps femoris.                                   |
| **Adductor Tubercle**   | Insertion for the hamstring part of the adductor magnus.                                                                                                                                 |
| **Lateral Condyle**     | Origin of the popliteus (from the lateral groove) and attachment of the fibular collateral ligament.                                                                                     |
| **Intercondylar Fossa** | Attachments for the Anterior Cruciate Ligament (medial surface of lateral condyle) and Posterior Cruciate Ligament (lateral surface of medial condyle).                                  |

> **Mnemonic for Cruciate Ligament Attachments on the Femur:**
> **LAMP**
> **L**ateral condyle (medial surface) $\rightarrow$ **A**nterior cruciate ligament
> **M**edial condyle (lateral surface) $\rightarrow$ **P**osterior cruciate ligament.

---

### Ossification and Medicolegal Importance
- **Primary Center:** One primary center appears for the shaft during the 7th week of intrauterine life (IUL).
- **Secondary Centers:** Four secondary centers appear:
  1.  Lower end: End of the 9th month of IUL.
  2.  Head: 1st year of life.
  3.  Greater trochanter: 4th year.
  4.  Lesser trochanter: 12th year.
- **Medicolegal Importance:** The secondary ossification center at the lower end of the femur appears almost precisely at the time of birth (end of 9th month IUL). In forensic medicine, the presence of this ossification center in a deceased newborn is used as concrete evidence to prove that the child was full-term and viable (capable of independent existence).

---

### Clinical Anatomy
- **Fracture of the Neck of the Femur:** Commonly occurs in individuals over 60 years of age, especially females, primarily due to osteoporosis and the degeneration of the calcar femorale. The main arterial supply to the head of the femur is derived from the retinacular arteries (branches of the medial circumflex femoral artery) traversing the neck. Intracapsular fractures compromise these arteries, inevitably leading to [[avascular necrosis]] of the femoral head.
- **Fracture of the Shaft:** In fractures involving the upper third of the shaft, the proximal segment is strongly flexed by the iliopsoas and laterally rotated by the short external rotators attached to the greater trochanter. Simultaneously, the distal segment is pulled upwards by the hamstring muscles and laterally rotated by the adductors.
- **Shenton’s Line:** On an anteroposterior radiograph, Shenton’s line is a smooth, continuous curve formed by the lower border of the neck of the femur and the upper border of the obturator foramen. This line is broken or distorted in cases of fracture of the neck of the femur or congenital dislocation of the hip.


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
