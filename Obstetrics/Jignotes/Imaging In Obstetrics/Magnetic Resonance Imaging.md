---
status: pending
tags: []
subject: Obstetrics
topic: Imaging In Obstetrics
up: 300
---

# Magnetic Resonance Imaging

### Magnetic Resonance Imaging (MRI) in Obstetrics

[[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic Resonance Imaging]] (MRI) is a highly advanced diagnostic modality utilized in obstetrics to obtain high-resolution, soft-tissue contrast images of both the maternal and fetal compartments. It serves as a vital adjunct to obstetric ultrasonography when sonographic findings are equivocal or limited by maternal or fetal factors.

#### Mechanism of Action
Magnetic Resonance Imaging utilizes powerful magnets to temporarily alter the energy state of tissue proteins, primarily hydrogen protons within the body's water molecules. 
*   Radiofrequency waves are applied to deflect the magnetic vector of these protons.
*   Once the radiofrequency source is turned off, the protons return to their baseline state, emitting radio waves of varying frequencies.
*   These emitted waves are received by radio coils wrapped around the body part and reconstructed by a computer to generate highly detailed images in the axial plane, sagittal plane, and coronal plane.

> [!warning] Diagram Alert
> Flowchart illustrating the alignment of hydrogen protons under a strong magnetic field, application of radiofrequency pulses, and the subsequent emission of signals to form an MRI image

#### Safety Profile in Pregnancy
MRI is widely considered safe during pregnancy as it relies on non-ionizing radiation, eliminating the teratogenic risks associated with [[Computed Tomographyscan|computed tomography]] and X-ray. 
*   **Fetal Safety:** The Expert Panel on MR Safety of the American College of Radiology states there are no documented deleterious effects or harmful human effects of MRI exposure on the developing fetus. It can be performed at any gestational age if the data is necessary for maternal or fetal care.
*   **Occupational Safety:** Pregnant healthcare providers can safely work around an MRI unit but are advised to avoid remaining in the MR scanner magnet room (Zone IV) while an active examination is in progress.

##### Contrast Agents
The use of paramagnetic contrast agents such as Gadolinium contrast requires strict caution during pregnancy.
*   Gadolinium crosses the placenta and results in high fetal tissue concentrations.
*   It is contraindicated in the first trimester.
*   In later pregnancy, it should only be administered if the diagnostic benefits overwhelmingly outweigh the potential fetal risks.
*   Contrast agents are also contraindicated in patients with [[Acute renal failure|renal failure]].

#### Contraindications to MRI
While safe for the fetus, maternal contraindications must be meticulously screened. 

*Mnemonic to remember MRI Contraindications: **CRAMPS***
*   **C** - Cochlear implants
*   **R** - Retained metal/shrapnel
*   **A** - Aneurysm clips (certain intracranial types)
*   **M** - Metallic foreign bodies (especially in the eye)
*   **P** - Pacemakers (internal cardiac) / Pumps (implanted infusion pumps)
*   **S** - Stimulators (neurostimulators/implanted defibrillators)
*(Note: Claustrophobia and severe maternal obesity act as relative contraindications).*

#### Maternal Indications for MRI
MRI provides exquisite detail of the maternal anatomy, particularly the abdomen, pelvis, and central nervous system. 

| System / Pathology | Specific Obstetric Indications |
| :--- | :--- |
| **Placental Abnormalities** | Modality of choice to determine the degree and extent of placenta accreta spectrum (accreta, increta, percreta), especially in women with a prior cesarean delivery. |
| **Central Nervous System (CNS)** | Excellent for diagnosing maternal CNS anomalies, brain tumors, spinal trauma, and evaluating cerebrovascular blood flow or cerebral edema in severe [[preeclampsia]] and [[eclampsia]]. |
| **Gastrointestinal / Urologic** | Used to evaluate right lower quadrant pain (e.g., suspected appendicitis) when ultrasound is inconclusive. MR urography is successful in diagnosing renal urolithiasis (kidney stones). |
| **Vascular** | Confirmation of pelvic vein thrombosis and vena caval thrombosis, which are common sources of [[Pulmonary Embolism   (Concept chapter Lung)\|pulmonary embolism]] in pregnant women. |
| **Pelvic Masses / Tumors** | Used for local staging of pelvic cancers (e.g., [[Carcinoma of Cervix\|cervical cancer]], [[endometrial cancer]]), evaluating ovarian masses, differentiating [[adenomyosis]] from uterine leiomyomas, and assessing deep pelvic endometriosis. |
| **Postpartum Complications** | Useful for the evaluation of puerperal infections, offering superior visualization of the bladder flap area following a cesarean section. |

#### Fetal Indications for MRI
Fetal MRI is an invaluable adjunct to targeted fetal sonography, providing views unobstructed by the maternal habitus or the calcifying fetal skull. Fast T2-weighted images produce hyperintense (bright) signals for [[cerebrospinal fluid]], providing exquisite detail.

*   **Fetal CNS Anomalies:** Allows pristine visualization of the posterior fossa, midline brain structures, and cerebral cortex without the near-field attenuation caused by the fetal skull. Common indications include suspected ventriculomegaly, agenesis of the corpus callosum, holoprosencephaly, and [[neural tube defects]] (e.g., spina bifida, [[anencephaly]]). 
*   **Chest and Neck Masses:** Superior evaluation of congenital diaphragmatic hernia (CDH), cystic adenomatoid malformation, and large neck masses to assess fetal airway patency (useful for planning an EXIT procedure).
*   **Fetal Abdomen:** Highly useful when sonographic visualization is heavily limited by severe [[oligohydramnios]] or extreme maternal obesity.
*   **Multiple Gestations:** Evaluation of complications in monochorionic twin gestation (e.g., assessing shared organs in [[conjoined twins]] or neurological damage in survivors of twin-twin transfusion syndrome).
*   **Fetal Surgery Planning:** Comprehensive assessment of fetal anatomy both before and after surgical interventions.

#### Advantages vs. Disadvantages of MRI

| Advantages | Disadvantages |
| :--- | :--- |
| Superior soft-tissue contrast resolution compared to ultrasound and CT. | High cost and potential lack of universal availability. |
| No exposure to [[Radiation Carcinogenesis#Ionizing Radiation\|ionizing radiation]], making it safe for the fetus. | Uncomfortable environment (highly noisy, enclosed space causing claustrophobia). |
| Ability to acquire images in multiple planes (axial, sagittal, coronal) simultaneously. | Strict contraindications in patients with metallic or electronic implanted devices. |
| Overcomes acoustic shadowing barriers present in ultrasound (e.g., maternal obesity, bone, oligohydramnios). | Severe artifacts can degrade images if the patient has orthopedic hardware (e.g., hip prosthesis, spinal implants). |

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
