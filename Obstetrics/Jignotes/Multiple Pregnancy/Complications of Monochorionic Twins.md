---
status: pending
tags: []
subject: Obstetrics
topic: Multiple Pregnancy
up: 115
---

# Complications of Monochorionic Twins

Monochorionic twins are at a significantly increased risk for adverse perinatal outcomes compared to dichorionic twins. This amplified risk is primarily attributed to the anatomical sharing of the two fetal circulations through anastomoses of placental arteries and veins. 

> [!warning] Diagram Alert
> flowchart showing the pathophysiology and progression of Twin-to-Twin Transfusion Syndrome and other vascular anastomosis complications

#### 1. Twin-to-Twin Transfusion Syndrome (TTTS)
Twin-to-Twin Transfusion Syndrome is a severe complication resulting from unbalanced unidirectional arteriovenous anastomoses within the chorionic plate. Blood is actively transfused from the donor twin to the recipient twin, leading to a cascade of hemodynamic imbalances. 

*   **Clinical Manifestations:** 
    *   **Recipient Twin (Plethoric):** Develops fluid overload, leading to polyuria and severe [[polyhydramnios]]. The recipient twin is at a high risk for [[congestive cardiac failure]] and hydrops fetalis. 
    *   **Donor Twin (Anemic):** Becomes hypovolemic, leading to decreased renal perfusion, oliguria, and severe [[oligohydramnios]] (creating the "stuck twin" appearance). Ironically, the smaller donor twin generally has a better overall outcome if they survive. 
*   **Prognosis:** Without intervention, the perinatal mortality rate in TTTS is approximately 70%. 

**Quintero Staging System for TTTS**
This system is used to categorize the severity of the disease and guide management.

| Stage | Diagnostic Criteria |
| :--- | :--- |
| **Stage I** | Discordant amniotic fluid volumes (polyhydramnios in recipient, oligohydramnios in donor), but urine is still visible sonographically within the bladder of the donor twin. |
| **Stage II** | Criteria of Stage I, plus urine is *not* visible within the donor bladder. |
| **Stage III** | Criteria of Stage II, plus abnormal Doppler studies of the umbilical artery, ductus venosus, or umbilical vein. |
| **Stage IV** | Presence of [[ascites]] or frank hydrops fetalis in either twin. |
| **Stage V** | Demise of either fetus. |

**Management of TTTS:**
Antenatal diagnosis is made by ultrasound with Doppler blood flow study in the placental vascular bed. Treatment modalities include:
*   **Repeated amniocentesis (amnioreduction):** To control polyhydramnios in the recipient twin.
*   **Septostomy:** Making a hole in the dividing amniotic membrane to equilibrate fluid.
*   **Laser photocoagulation:** The definitive treatment to interrupt the anastomotic vessels on the chorionic plate.
*   **Selective reduction (feticide):** Considered when the survival of both fetuses is at extreme risk. 

#### 2. Twin Anemia Polycythemia Sequence (TAPS)
Twin Anemia Polycythemia Sequence is a form of chronic fetofetal transfusion characterized by a significant discrepancy in fetal hemoglobin levels between the twins, *without* the severe amniotic fluid volume discrepancies characteristic of TTTS.

*   **Etiology:** Can be spontaneous (typically occurring after 26 weeks) or iatrogenic (occurring in up to 13% of pregnancies following laser photocoagulation for TTTS, developing within 5 weeks of the procedure).
*   **Diagnosis:** Diagnosed antenatally using Middle cerebral artery peak systolic velocity (MCA-PSV) via Doppler.
    *   **Donor Twin:** MCA-PSV > 1.5 multiples of the median (MoM), indicating severe fetal anemia.
    *   **Recipient Twin:** MCA-PSV < 1.0 MoM, indicating [[polycythemia]].

#### 3. Twin Reversed Arterial Perfusion (TRAP) Sequence / Acardiac Twin
Twin Reversed Arterial Perfusion sequence is an extreme and rare complication caused by a large placental arterio-arterial anastomosis. 

*   **Pathophysiology:** 
    *   **Acardiac Twin (Recipient):** Fails to develop a normal heart (acardiac acephalus or amorphous mass) and receives deoxygenated blood driven by the pump twin.
    *   **Pump Twin (Donor):** Must pump blood for both fetuses, placing massive strain on its cardiovascular system. 
*   **Complications:** The donor twin is at extremely high risk for cardiac failure and mortality.
*   **Management:** Expectant management in very mild cases, or [[laser ablation]] of the communicating vessels to save the pump twin.

#### 4. Single Fetal Demise
The death of one fetus in a monochorionic pregnancy poses catastrophic risks to the surviving co-twin. 
*   **Mechanism:** When one twin dies after the first trimester, the shared vascular anastomoses act as a conduit for a massive, sudden shift of blood from the surviving twin into the low-resistance vascular bed of the deceased twin. 
*   **Consequences:** This acute hypovolemia and [[Postural Hypotension|hypotension]] in the survivor can lead to significant neurological damage or subsequent death of the surviving fetus. 

#### 5. Complications specific to Monochorionic Monoamniotic (MCMA) Twins
Only about 2% of all twins are monochorionic monoamniotic twins, sharing not only the placenta but also a single amniotic sac.

*   **Cord Entanglement:** Due to the lack of a dividing membrane, the umbilical cords frequently entangle. This can lead to pathological umbilical vessel constriction and a high perinatal mortality rate. It is diagnosed using color-flow Doppler sonography. Medical management may involve maternal administration of Sulindac (a prostaglandin synthase inhibitor) to reduce fetal urine output and movements, creating borderline oligohydramnios to limit further entanglement.
*   **Conjoined Twins:** A rare anomaly (1.3 per 100,000 births) unique to monoamniotic gestations resulting from late incomplete cleavage of the embryonic disc. Perinatal survival depends heavily on the specific anatomical structures shared; major cardiovascular connections generally lead to high mortality.

> **Mnemonic for Monochorionic Complications:**
> **"T-A-P-S & C-O-R-D-S"**
> **T** - **T**win-to-Twin Transfusion Syndrome (TTTS)
> **A** - **A**cardiac Twin (TRAP sequence)
> **P** - **P**olycythemia/Anemia Sequence (TAPS)
> **S** - **S**ingle Fetal Demise
> **&**
> **C** - **C**onjoined Twins (if monoamniotic)
> **O** - **O**ligohydramnios (Stuck twin in TTTS)
> **R** - **R**ight heart failure (in recipient/pump twins)
> **D** - **D**oppler required for diagnosis (MCA-PSV)
> **S** - **S**hared Placenta (The root cause)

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
