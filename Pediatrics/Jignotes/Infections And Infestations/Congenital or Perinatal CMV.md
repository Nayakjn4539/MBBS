---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 243
---
# Congenital and Perinatal Cytomegalovirus (CMV)

**Introduction and Epidemiology**
*   Cytomegalovirus (CMV) belongs to the herpes virus family.
*   It is the most common TORCH infection in developed countries.

**Modes of Transmission**
*   **Antenatal (Congenital):** Occurs via transplacental transmission. Infection contracted during the initial weeks of pregnancy is highly associated with severe neurological impairment.
*   **Perinatal/Postnatal:** Transmission can occur during birth (exposure to maternal genital tract), through breastfeeding, or from other infected children who asymptomatically secrete the virus.
*   **Acquired (Immunocompromised children):** Can be transmitted via [[Cross Matching and Principles of Blood Transfusion|blood transfusion]], chemotherapy, or [[organ transplantation]].

**Clinical Features**
While approximately 80% of babies with congenital CMV are completely normal or asymptomatic at birth, symptomatic infants typically present with widespread disease.
*   **Systemic Manifestations:**
    *   Intrauterine growth restriction (IUGR).
    *   Hepatosplenomegaly (a very prominent feature).
    *   [[Jaundice]].
    *   Petechiae and [[Hemorrhagic Disorders|purpura]].
    *   Hematological abnormalities including severe [[Drug Induced Thrombocytopenia\|thrombocytopenia]] and [[Definition and Classification of Anemia|anemia]].
*   **Neurological Manifestations:**
    *   Microcephaly or, less commonly, [[hydrocephalus]].
    *   Developmental delay.
    *   [[Sensorineural Deafness|Deafness]]: CMV is the most common cause of non-genetic [[sensorineural hearing loss]] in children.
*   **Ocular Manifestations:**
    *   General: [[Cataract]], optic nerve abnormalities, and microphthalmos.
    *   [[Keratitis]]: May manifest as punctate epithelial lesions, or as a dendritic or geographical ulcer. Stromal keratitis presents with epithelial edema, stromal thickening, and keratic precipitates.
    *   [[Anterior Uveitis|Uveitis]] and retinochoroiditis.
    *   Retinal involvement: Bilateral progressive white areas of retinitis, exudates associated with hemorrhage, [[vasculitis]], vitritis, and necrosis.
*   **Disseminated Infection:** In older, immunocompromised children (e.g., those with HIV), disseminated CMV can cause retinitis, pneumonitis, hepatitis, and colitis.

**Investigations and Diagnosis**
*   **Neuroimaging:**
    *   [[Computed Tomographyscan|CT scan]] or [[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic Resonance Imaging]] of the brain typically reveals ventriculomegaly and characteristic periventricular calcification.
    *   MRI may also show abnormal areas of increased signal in the periventricular and deep white matter indicating white matter injury.
*   **Laboratory Tests:**
    *   **Viral culture:** Considered the gold standard; usually performed on a urine sample.
    *   **Polymerase chain reaction (PCR):** Used for the amplification and detection of viral DNA.
    *   **Serology:** Detection of CMV IgM from fetal blood (which is about 70% sensitive) and testing for low avidity [[IgG]].

**Treatment and Management**
*   **Maternal Treatment (During Pregnancy):** Administration of CMV globulin at a dose of 200 mg/kg at diagnosis, followed by a monthly dose of 100 IU/kg.
*   **Infant Systemic Therapy:**
    *   Intravenous [[Valganciclovir|Ganciclovir]] administered at 6 mg/kg/day divided twice daily (bd) for a duration of 6 weeks.
    *   Oral Valganciclovir at 15 mg/kg twice daily (bd) for 6 weeks is an available option. *Tip:* If prolonged intravenous access is not feasible, therapy can be safely shifted from IV ganciclovir to oral valganciclovir syrup after the first 2–3 weeks.
    *   For severe disseminated disease or posterior segment ocular involvement, intravenous antivirals such as [[Acyclovir]] may be required.
*   **Ocular Therapy:**
    *   *Epithelial Keratitis:* Treated with topical acyclovir ointment (3%), ganciclovir gel (0.15%), or trifluorothymidine drops (1%).
    *   *Stromal Keratitis:* Requires a combined approach utilizing Corticosteroids and anti-viral agents.

**Prognosis and Follow-up**
*   **Prognostic Indicators:** A good outcome is strongly predicted by a normal head circumference, normal neuroimaging findings, and the timely initiation of proper treatment.
*   **Follow-up Protocol:** Due to the high risk of delayed-onset hearing loss, a formal hearing test using Brainstem Evoked Response Audiometry (BERA) must be conducted every 6 months until the child reaches 3 years of age, and then yearly until 6 years of age.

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
