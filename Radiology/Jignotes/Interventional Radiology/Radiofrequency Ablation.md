---
status: pending
tags: []
subject: Radiology
topic: Interventional Radiology
up: 216
---

# Radiofrequency Ablation

# Radiofrequency Ablation (RFA) in Interventional Radiology

## Core Principles and Mechanisms of Action
Radiofrequency Ablation (RFA) is a minimally invasive technique that utilizes thermal energy to produce coagulative necrosis within target tissues. It is a mature thermal ablative technology that produces large, predictable treatment volumes with a low complication rate.

*   **Thermal Dynamics:** RFA achieves tumor destruction by generating temperatures between 50 to 110 degrees Celsius. 
*   **The Charring Effect:** Temperatures above 105 degrees Celsius must be avoided because they char the tissues, which creates an insulating layer that actually decreases the effective depth of penetration of the RF energy.
*   **Equipment:** Commercially available systems consist of an electric generator and needle electrodes. The generator applies an alternating current (AC) of approximately 500 Khz with a power output ranging from 150 to 250 Watts. 
*   **Electrodes:** Electrodes range from 17G to 14G and come in various designs, including straight, clustered, or umbrella configurations featuring multiple retractable prongs. Grounding pads are placed on the patient's thighs or back to complete the electrical circuit.
*   **Ablation Geometry:** The ablation zone is typically an elongated or squashed sphere. To treat larger tumors, multiple overlapping ablations are performed, starting at the interface of the tumor and normal tissue to reduce the cooling effect of adjacent blood flow.
*   **Track Ablation:** At the conclusion of the procedure, the percutaneous track is thermally ablated as the heated electrode is withdrawn; this crucial step prevents tumor seeding and bleeding.

**Mnemonic to remember the core RFA steps: HEAT**
*   **H**igh-frequency alternating current (~500 Khz) generates thermal energy.
*   **E**lectrode placement with corresponding grounding pads on the thighs to complete the circuit.
*   **A**blation overlapping for larger tumors, ensuring the entire volume is covered with a small rim of normal tissue.
*   **T**rack ablation during needle withdrawal to prevent tumor seeding.

## Renal RFA
RFA is highly effective for renal cell carcinoma (RCC), particularly in patients who are high-risk surgical candidates, have a solitary kidney, have multifocal tumors (e.g., Von Hippel-Lindau), or refuse surgery.

*   **Ideal Lesions:** Stage 1a RCC is the most suitable. Tumors measuring up to 4 cm have a complete ablation rate of 90-100%. Effectiveness drops sharply for tumors larger than 5 cm, with complete ablation falling to approximately 25%. Peripheral, exophytic lesions are much easier to ablate successfully than central tumors.
*   **Image Guidance:** CT guidance is vastly preferred over Ultrasound (US) because it clearly visualizes the tumor, maps the relationship to adjacent structures, and allows for the immediate detection of procedure-related complications.
*   **Organ Protection Techniques:**
    *   *Hydrodissection:* A minimum of 5 mm of intervening fat is required between the bowel and the tumor. If this is not present, a 22G needle is used to inject 100 to 1000 mls of 5% dextrose between the structures to physically push the bowel away from the thermal zone.
    *   *Pyeloperfusion:* For centrally located tumors (which must be >1 cm from the ureter/pelvis), the renal collecting system can be protected from thermal injury by continuously perfusing the area with 5% dextrose via antegrade or retrograde ureteric stents.
*   **Complications:** Serious complications occur in about 1% of cases. These include hematuria (which usually resolves within 24 hours), perinephric hematoma, pneumothorax, ureteric strictures, bowel damage, and neuropraxia of the genitofemoral or lumbar nerves.

## Hepatic (Liver) RFA
RFA has largely replaced Percutaneous Ethanol Injection (PEI) for primary and secondary liver tumors because it produces larger, more predictable volumes of necrosis in fewer treatment sessions.

*   **Indications:** Treatment of Hepatocellular Carcinoma (HCC) and liver-dominant metastatic disease (most frequently colorectal carcinoma). 
*   **Selection Criteria:** Patients with HCC should have preserved liver function (Child-Pugh A or B) and be ineligible for transplantation. Most units limit treatment to patients with up to five lesions, each less than 4 cm in diameter. 
*   **Outcomes:** Patients with a single metastasis less than 4 cm can achieve impressive 5-year survival rates of up to 40%. For those with multiple lesions, the 5-year survival rate ranges between 18% and 30%.

## Pulmonary (Lung) RFA
*   **Indications:** Applied in Stage I non-small cell lung cancer (NSCLC) and for pulmonary metastatic disease.
*   **Patient Selection Mnemonic:** The **"Rule of 3's"**:
    *   Less than **3** lesions
    *   Less than **3** cm in diameter
    *   Less than **3** cm from the chest wall (this can be relaxed by experienced operators)
*   **Complications & Outcomes:** The overall 30-day mortality is 3.9%, but pulmonary RFA carries a high risk of pneumothorax, occurring in 28% of patients (though only 10% will require active aspiration or drainage).

## Musculoskeletal and Venous Applications
*   **Bone Tumors:** RFA provides a 90-95% cure rate for osteoid osteomas and osteoblastomas. Under CT guidance, a co-axial drill system is used to penetrate the bone, and a thin (1 mm) RF probe is placed directly into the lesion's nidus for 4-5 minutes of thermal treatment. It is also used for facet joint denervation (medial branch rhizotomy) and palliation of painful bony metastases.
*   **Endoluminal Venous Ablation:** Used to treat varicose veins. A large volume of 0.1% diluted Lidocaine is injected to create "tumescent anesthesia," which provides pain relief and compresses the vein. Under US guidance, an RF catheter is advanced to the saphenofemoral junction (SFJ). The generator heats the tip to 85 +/- 3 degrees Celsius, and the catheter is slowly withdrawn at a rate of 2.5 cm every few seconds to seal the vessel.

## Summary Comparison of Target Organs

| Target Organ | Ideal Lesion Characteristics | Unique Procedural Considerations & Adjuncts |
| --- | --- | --- |
| **Kidney** | Stage 1a RCC <br> < 4 cm diameter <br> Peripheral/Exophytic | Hydrodissection (5% dextrose) for bowel protection <br> Pyeloperfusion to protect collecting system/ureters |
| **Liver** | HCC (Child-Pugh A/B) or Mets <br> < 4 cm diameter <br> Up to 5 lesions | Can be combined with Percutaneous Ethanol Injection (PEI) for lesions near heat-sensitive structures |
| **Lung** | Stage I NSCLC or Mets <br> Rule of 3s (<3 lesions, <3cm size, <3cm from pleura) | High risk of pneumothorax (28%) <br> Check FEV1 prior to procedure |
| **Bone** | Osteoid Osteoma nidus <br> Painful bony metastases | Uses a thin 1 mm RF probe <br> Requires co-axial drill system to penetrate the bone cortex |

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
