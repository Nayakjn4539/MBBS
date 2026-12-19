---
status: pending
tags: []
subject: Pathology
topic: Blood Vessels
up: 381
---

# Thrombophlebitis

### Thrombophlebitis and Phlebothrombosis

**Definitions & Terminology**
*   **Thrombophlebitis**: Refers to the inflammation of a vein wall associated with thrombus formation.
*   **[[Phlebothrombosis]]**: Refers to the formation of a venous thrombus without preexisting inflammation. 
*   *Note:* In clinical and pathological practice, these terms are used largely interchangeably. This is because a venous thrombus invariably induces a secondary inflammatory response in the vessel wall, and primary venous inflammation highly predisposes the vessel to thrombosis.

> [!warning] Diagram Alert
> flowchart showing the interplay between endothelial injury, stasis, and hypercoagulability (Virchow's Triad) leading to venous thrombosis

### Common Anatomic Sites
The location of the venous thrombus often dictates its clinical presentation and its potential for life-threatening complications.

| Site of Involvement | Specific Veins/Regions | Clinical Context & Pathogenesis |
| :--- | :--- | :--- |
| **Lower Extremities (90%)** | Deep veins ([[Deep vein thrombosis]]), Saphenous veins | Most common site overall. Associated with venous stasis, prolonged bed rest, immobilization, and hypercoagulable states. |
| **Male Pelvis** | Periprostatic venous plexus | Associated with prostatic disease or urologic surgeries. |
| **Female Pelvis** | Pelvic veins | Associated with pregnancy, delivery, or [[pelvic inflammatory disease]]. |
| **Abdominal Cavity** | Portal vein, Mesenteric veins | Often secondary to localized abdominal infections (e.g., [[acute appendicitis]], [[peritonitis]], [[acute salpingitis]], and pelvic abscesses). |
| **Upper Extremities** | Superficial veins of the arm | Often iatrogenic, following venepuncture or prolonged intravenous catheterization. |

### Clinical Variants

#### 1. Superficial Thrombophlebitis
*   Typically develops in varicosities involving the saphenous veins of the lower limbs.
*   **Clinical Features:** Presents with local congestion, focal swelling ([[edema]]), severe pain, and palpable tenderness along the anatomic course of the vein.
*   **Complications:** The impaired venous drainage predisposes the overlying skin to minor trauma, leading to secondary infections and the development of varicose ulcers. *Importantly, embolization from superficial veins is very rare.*

#### 2. Deep Vein Thrombosis (DVT)
*   Involves the deeper, larger veins of the leg (e.g., popliteal, femoral, and iliac veins).
*   **Clinical Features:** May be completely asymptomatic in up to 50% of patients due to the prompt opening of collateral venous circulation. When symptomatic, it causes marked lower extremity edema, cyanosis, heat, and pain (e.g., calf pain on dorsiflexion of the foot, known as Homan's sign).
*   **Complications:** High risk of clot dislodgement leading to a potentially fatal [[Pulmonary Embolism   (Concept chapter Lung)|pulmonary embolism]].

#### 3. Migratory Thrombophlebitis (Trousseau Syndrome)
*   A classic [[paraneoplastic syndrome]] characterized by the recurrent appearance of venous thrombi in varying, changing locations across the body (migratory pattern).
*   **Associations:** Strongly associated with deep-seated visceral malignancies, especially mucinous adenocarcinomas of the pancreas, lung, and gastrointestinal tract.
*   **Pathogenesis:** Tumors elaborate procoagulant factors (like tissue factor or mucin) into the bloodstream that trigger a systemic hypercoagulable state.

> **Mnemonic for Trousseau Syndrome associations:**
> **PANC**
> **P**ancreatic carcinoma (most classic association)
> **A**denocarcinoma (especially mucinous)
> **N**eoplasms of the lung/stomach
> **C**oagulation cascade systemic activation

### Morphology

#### Gross Features
*   The affected veins may appear externally normal or be distinctly distended and firm to palpation.
*   The lumen contains a mural thrombus (attached to one side of the wall, allowing some blood flow) or an occlusive thrombus (completely blocking the lumen).
*   Fresh thrombi are red-blue and gelatinous. They often propagate in the direction of blood flow (towards the heart), forming a poorly attached tail that is highly prone to fragmentation.

#### Microscopic Features
*   **Early Stage:** The thrombus is firmly attached to the tunica intima. It typically displays classic **Lines of Zahn**, which are alternating pale layers of [[platelets]] and [[Coagulation Cascade)|fibrin]] intermixed with dark layers of trapped red blood cells.
*   **Inflammatory Response:** The physical presence of the thrombus induces an inflammatory and reparative response from the [[Mechanisms maintining Fluidity of Blood|endothelial cells]] and underlying tissue. An infiltrate rich in mononuclear inflammatory cells is seen extending from the vessel wall into the thrombus.
*   **Late Stage (Organization):** Fibroblastic proliferation and capillary ingrowth (granulation tissue) organize the thrombus. Over time, this may result in complete resolution, or it transforms into a thick-walled fibrous vein with **recanalization** (the formation of new, smaller vascular channels through the organized thrombus to restore partial flow).

> [!warning] Diagram Alert
> illustration showing the microscopic cross-section of an organizing venous thrombus with lines of Zahn, mononuclear cell infiltrate, and early capillary recanalization

### Complications and Fate of Venous Thrombi
1.  **Resolution:** Small thrombi may be completely dissolved by the host's fibrinolytic system (driven by Fibrinolytics activity).
2.  **Organization and Recanalization:** Fibrosis of the clot with the creation of new, small vascular channels that re-establish a degree of blood flow.
3.  **Propagation:** The thrombus enlarges and extends proximally towards the heart, increasing the mass and the risk of fragmentation.
4.  **Embolization:** The most feared and clinically significant complication. Fragments break off to form a thromboembolus. If originating from the deep leg veins, the embolus travels through the right side of the heart and lodges in the pulmonary arterial tree, causing a pulmonary embolism.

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
