---
status: Exam
tags: []
subject: Community medicine
topic: Epidemiology Of Communicable Diseases
up: 159
---

# Prevention of parent to child transmission of HIV

### Prevention of Parent to Child Transmission (PPTCT) of HIV

#### <u>Overview and Transmission Dynamics</u>
*   **Transmission Rate:** Without any intervention, the risk of Mother-to-Child Transmission (MTCT) is **30%** in developing countries (like India) and **20%** in developed countries. 
*   **Modes of Vertical Transmission:** 
    1. **Transplacental (in utero):** Highest risk if the mother is newly infected or in advanced AIDS.
    2. **Intrapartum (during delivery):** Contact with maternal blood and cervicovaginal secretions.
    3. **Postpartum (breastfeeding):** Accounts for an additional 12–15% risk of transmission.

#### <u>The National PPTCT Package (NACP Guidelines)</u>
The National AIDS Control Programme (NACP) has shifted from an "ANC-Centric" to a **"Family-Centric" approach** to eliminate the vertical transmission of HIV.

**1. Universal Screening:**
*   Routine offer of HIV counseling and testing to *all* pregnant women enrolled in antenatal care.
*   **"Opt-out" Testing:** Testing is performed routinely unless the patient explicitly declines. 

**2. Maternal Antiretroviral Therapy (ART):**
*   **Rule:** Provide **life-long ART** to ALL pregnant and breastfeeding HIV-infected women, *regardless* of CD4 count or WHO clinical stage.
*   **Preferred First-Line Regimen (Triple ARV Prophylaxis):** A single Fixed-Dose Combination (FDC) pill given once daily.

| Drug | Dosage |
| :--- | :--- |
| **Tenofovir (TDF)** | 300 mg once daily |
| **Lamivudine (3TC)** | 300 mg once daily |
| **Efavirenz (EFV)** | 600 mg once daily |

*(Note: In women with prior exposure to NNRTIs like NVP/EFV, the regimen is TDF + 3TC + Lopinavir/Ritonavir.)*

**3. Safe Delivery Practices:**
*   **Promotion of Institutional Deliveries:** Ensure safe delivery by skilled birth attendants.
*   **Elective Caesarean Section:** Can reduce transmission by **50%**, though in resource-limited settings, normal vaginal delivery is conducted with strict adherence to universal precautions.
*   Avoid prolonged rupture of membranes, unnecessary episiotomies, and instrumental deliveries.

**4. Infant Prophylaxis:**
*   **Drug of Choice:** **Nevirapine (NVP)**.
*   **Dosage & Duration:** Daily NVP drops starting immediately at birth and continued for a minimum of <u>6 weeks</u>, irrespective of whether the infant is exclusively breastfed or on replacement feeding.
*   *Dosing guide:* <2000g gets 2 mg/kg OD; 2000-2500g gets 10 mg OD; >2500g gets 15 mg OD.

**5. Infant Feeding Guidelines (IYCF):**
*   **Exclusive Breastfeeding (EBF):** Strongly recommended for the first <u>6 months</u> of life, followed by complementary feeding.
*   **Mixed feeding is strictly prohibited:** Giving breast milk along with other fluids/formula damages the infant's gut lining, massively increasing the risk of HIV crossing the mucosal barrier.

**6. Early Infant Diagnosis (EID):**
*   Maternal IgG antibodies cross the placenta, making standard ELISA tests highly inaccurate (false positive) for infants up to 15-18 months of age.
*   **Investigation of Choice (IOC):** **HIV-DNA PCR**.
*   **Schedule:** Tested at **6 weeks** of age (coincides with the first immunization visit), followed by testing at 6 months, 12 months, and 6 weeks after cessation of breastfeeding.
*   **Confirmation:** Final confirmation of HIV status is done at **18 months** using standard antibody tests.

---

#### <u>Mnemonic to Remember PPTCT Strategy</u>
To easily recall the steps for preventing vertical transmission, remember **"PREVENT"**:
*   **P** - **P**rovide universal screening (*Opt-out* testing)
*   **R** - **R**egimen for mother (*TDF + 3TC + EFV* life-long)
*   **E** - **E**lective CS / Institutional delivery
*   **V** - **V**iral load suppression (Aim of continuous ART)
*   **E** - **E**xclusive Breastfeeding for 6 months
*   **N** - **N**evirapine prophylaxis for the neonate (*6 weeks*)
*   **T** - **T**est the infant (*DNA-PCR at 6 weeks*)

---

#### <u>Clinical Relevance</u>
*   **Window Period & Neonatal Testing:** If a newborn tests positive via ELISA, do not immediately declare them HIV positive! Maternal antibodies persist for up to 18 months. Always rely on **DNA-PCR** to detect the actual viral genetic material in the infant's blood. 
*   **Co-trimoxazole Preventive Therapy (CPT):** Started for the HIV-exposed infant from <u>6 weeks of age</u> to prevent opportunistic infections (like *Pneumocystis jirovecii* pneumonia), continuing until HIV infection is definitively ruled out after breastfeeding completely stops.

> [!warning] Diagram Alert
> Flowchart illustrating the timeline of PPTCT starting from Antenatal Care (Opt-out screening -> TDF+3TC+EFV initiation) -> Delivery (Institutional delivery -> Infant Nevirapine for 6 weeks) -> Postnatal (Exclusive breastfeeding for 6 months -> Early Infant Diagnosis using DNA PCR at 6 weeks and 6 months -> Final ELISA confirmation at 18 months)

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
