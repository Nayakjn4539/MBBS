---
status: pending
tags: []
subject: Dermatology
topic: Vascular Disorders
up: 168
---

# Unilateral Nevoid Telangiectasia

*Note: The provided sources primarily contain bibliographic references regarding this specific condition. Therefore, comprehensive clinical descriptions below are supplemented with external medical knowledge to enhance understanding. You may want to independently verify the information not directly cited from the sources.*

### Definition and Pathophysiology
Unilateral nevoid telangiectasia (UNT), also known as unilateral nevoid telangiectasia syndrome (UNTS), is a rare vascular anomaly. It is characterized by the localized proliferation of superficial blood vessels in the skin. 

*   **Pathogenesis:** The exact cause remains a subject of ongoing research, but it is theorized to result from a localized somatic mutation (mosaicism) that makes the affected skin highly sensitive to circulating estrogen. 
*   **Angiogenic Factors:** Studies have also demonstrated positive immunoreactivity for vascular endothelial growth factor (VEGF), indicating that localized angiogenic stimuli play a significant role in the development of these vascular lesions.

> [!warning] Diagram Alert
> illustration showing a unilateral dermatomal distribution of superficial red telangiectasias on a patient's limb or trunk

### Clinical Features
*   **Morphology:** Presents as fine, blanchable, red, thread-like lines or macules representing dilated capillaries (telangiectasias). 
*   **Distribution:** Strictly unilateral. It typically follows a dermatomal distribution or the lines of Blaschko. It can present on various body parts, including the lower extremity in pediatric patients.
*   **Symptoms:** Generally asymptomatic; patients primarily seek consultation for cosmetic concerns. 

### Classification and Associated Conditions
Unilateral nevoid telangiectasia is broadly classified into two main types: **Congenital** and **Acquired**.

| **Classification** | **Onset** | **Common Triggers and Associations** |
| :--- | :--- | :--- |
| **Congenital UNT** | Present at birth or during early childhood. | Believed to be purely related to somatic mosaicism without an absolute requirement for a systemic trigger. |
| **Acquired UNT** | Develops later in life, particularly during puberty or adulthood. | Triggered by states of elevated estrogen (pregnancy, puberty, liver disease). <br><br> Strongly associated with underlying liver pathologies, notably chronic hepatitis B virus infection and chronic hepatitis C virus infection. <br><br> May rarely be accompanied by neurological disorders. |

*Mnemonic to remember key associations of Acquired UNT:*
**UNT-HEPV**
*   **U**nilateral **N**evoid **T**elangiectasia
*   **H**epatitis (B and C)
*   **E**strogen excess 
*   **P**ulsed dye laser (Treatment)
*   **V**EGF (Pathogenesis)

### Diagnosis
*   **Clinical Evaluation:** Diagnosis is largely clinical, based on the characteristic unilateral distribution of telangiectasias and patient history (e.g., recent pregnancy, liver disease).
*   **Laboratory Investigations:** Because of its strong association with hepatic disease, patients presenting with acquired UNT should be screened for underlying [[Chronic Liver Disease|liver disease]], specifically testing for hepatitis B virus and [[Hepatitis C|hepatitis C virus]]. Liver function tests (LFTs) and estrogen levels may also be evaluated. 
*   **Histopathology:** A skin biopsy will demonstrate dilated, thin-walled capillaries in the upper dermis without significant inflammation. 

### Management and Treatment
*   **Observation:** Because the condition is benign, reassurance and observation are completely appropriate for asymptomatic patients.
*   **Treatment of Underlying Disease:** If acquired secondary to a systemic trigger (like pregnancy), the lesions may fade spontaneously once estrogen levels normalize postpartum. Managing underlying hepatic infections is also critical. 
*   **Laser Therapy:** For patients seeking cosmetic improvement, the pulsed dye laser (PDL) is considered a highly effective and standard treatment modality that specifically targets the hemoglobin in the dilated vessels to clear the telangiectasias.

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
