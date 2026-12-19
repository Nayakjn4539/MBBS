---
status: pending
tags: []
subject: Anatomy
topic: Structures
up: 36
---

# Vein

### Classification of Veins
Veins are tubular organs responsible for returning deoxygenated blood (except [[pulmonary veins]] and umbilical veins) back to the heart. Based on their diameter and histological features, they are classified into four main groups:
*   **Venules**: Diameter of 10–100 µm.
*   **Small veins**: Diameter of 0.1–1 mm.
*   **Medium-sized veins**: Diameter of 1–10 mm.
*   **Large veins**: Diameter >10 mm.

### General Histological Architecture
Like most blood vessels, the wall of a vein consists of three concentric layers, though the boundaries between these tunics are often less distinct compared to arteries.

*   **Tunica intima**: The innermost layer. It consists of an endothelium (lined by simple squamous epithelial cells), a thin layer of subendothelial connective tissue, and an indistinct or sometimes absent internal elastic lamina.
*   **Tunica media**: The middle layer. It is notably thinner than its arterial counterpart and consists of a few layers of circularly arranged smooth muscle fibers interspersed with collagen fibers and some elastic fibers. 
*   **Tunica adventitia**: The outermost and typically the thickest layer in veins. It consists of loose [[connective tissue]], vasa vasorum (vessels supplying the vessel wall), nervi vasorum (nerve fibers), and lymphatics.

> [!warning] Diagram Alert
> Cross-section of a generalized vein demonstrating the collapsed lumen, thin tunica media, and prominent tunica adventitia containing vasa vasorum

---

### Detailed Histology by Vein Type

#### 1. Large Veins
Large veins return blood directly to the heart. Examples include the [[superior vena cava]] (SVC), [[inferior vena cava]] (IVC), and [[portal vein]].
*   **Tunica intima**: Thin, with a small amount of subendothelial connective tissue. The internal elastic lamina is fragmented but can sometimes help distinguish the intima from the media.
*   **Tunica media**: Very thin, containing only a few layers of circular smooth muscle fibers.
*   **Tunica adventitia**: **The most prominent layer**. A defining histological feature is the presence of prominent longitudinal bundles of smooth muscle fibers seen as muscular patches in cross-section. It also contains extensive vasa vasorum.
*   *Special Features*:
    *   **Myocardial sleeves**: The tunica adventitia of the superior vena cava and inferior vena cava near the heart contains extensions of atrial myocardial tissue (striated cardiac muscle), which can sometimes be the source of [[atrial fibrillation]].
    *   **Valves**: Generally absent in the largest veins like the SVC and IVC.

#### 2. Medium-Sized Veins
Most of the named veins in the body (e.g., great saphenous vein, [[cephalic vein]], [[median cubital vein]]) fall into this category. They usually accompany medium-sized arteries.
*   **Tunica intima**: Thin. The internal elastic lamina and external elastic lamina are generally absent or poorly defined.
*   **Tunica media**: Contains loosely organized circularly arranged smooth muscle fibers mixed with collagen fibers and elastic fibers.
*   **Tunica adventitia**: Thick, composed of loose fibroelastic connective tissue.
*   **Venous valves**: Folds of the tunica intima projecting into the lumen to prevent the retrograde (backward) flow of blood. These are especially prominent in the veins of the lower limbs to counteract gravity.
*   *Exceptions*: Some medium-sized veins naturally lack valves, such as the [[emissary veins]] of the head and neck and the [[Thebesian veins]] in the myocardium.

#### 3. Venules and Small Veins
*   **Postcapillary venules**: Receive blood directly from capillaries. They have an endothelium resting on a basal lamina with surrounding pericytes. They are the primary site for the exchange of cells and fluid during [[inflammation]].
*   **High endothelial venules (HEVs)**: Specialized postcapillary venules found in lymphoid tissue (e.g., [[lymph nodes]], palatine tonsils). They are uniquely lined by cuboidal endothelial cells rather than squamous cells and play a crucial role in lymphocyte homing.
*   **Small veins**: Drain blood from muscular venules. They feature 2–3 continuous layers of smooth muscle cells and a defined tunica adventitia.

#### 4. Highly Specialized Veins
*   **Great saphenous vein**: Often referred to as a "muscular vein" because it contains unusually abundant smooth muscle fibers in *all* of its tunics to handle the high hydrostatic pressure of the lower limb.
*   **Central adrenomedullary vein**: Contains unique, longitudinally oriented smooth muscle cushions within the tunica media.

---

### Comparative Histology: Vein vs. Artery

| Feature | Vein | [[Artery]] |
| :--- | :--- | :--- |
| **Overall Wall Thickness** | Thinner | Thicker |
| **Lumen Shape** | Irregular, often collapsed | Regular, round, and patent |
| **Thickest Tunic** | Tunica adventitia | Tunica media |
| **Tunica media** | Thin; few smooth muscle layers | Thick; abundant smooth muscle/elastic laminae |
| **Internal elastic lamina** | Absent or poorly defined | Distinct and prominent |
| **Venous valves** | Present (in medium-sized veins) | Absent |

*Mnemonic for Vein features:* **V-E-I-N-S**
**V**alves are present
**E**xpandable / irregularly shaped lumen (collapses easily)
**I**ntima is very thin
**N**o prominent elastic laminae
**S**uperior adventitia (thickest layer)

---

### Applied Anatomy and Clinical Significance

*   **Phlebitis**: Inflammation of a vein wall. If accompanied by a blood clot, it is termed [[thrombophlebitis]].
*   **[[Varicose Veins]]**: Abnormally dilated and tortuous veins, most commonly seen in the lower limbs. Caused by the failure/incompetence of venous valves, decreased vascular smooth muscle tone, or prolonged standing. This allows blood to pool under gravity. Hemorrhoids (piles) are a specific type of varicose veins occurring in the [[anal canal]].
*   **Deep-Vein Thrombosis (DVT)**: Formation of a blood clot (thrombus) in a deep vein, commonly in the leg. Due to the sluggish flow of venous blood, clots can easily form. If a portion of the clot breaks off, it can travel through the inferior vena cava and right heart to block the pulmonary circulation, causing a potentially fatal pulmonary embolism.
*   **Venous Insufficiency**: A chronic condition where veins struggle to send blood from the legs back to the heart, manifesting as spider veins, varicose veins, and [[edema]] due to fluid leaking from the postcapillary venules into the tissues.
*   **Aortocaval Compression Syndrome**: Compression of the inferior vena cava and [[abdominal aorta]] by a gravid uterus when a pregnant woman lies supine. This dramatically reduces venous return, leading to severe maternal hypotension and potential loss of consciousness.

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
