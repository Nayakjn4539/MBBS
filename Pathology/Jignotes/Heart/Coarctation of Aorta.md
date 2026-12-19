---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 401
---

# Coarctation of Aorta

*(Note: The provided sources primarily classify this condition generally as an obstructive congenital heart disease comprising 5-7% of cases. Since detailed pathology is not extensively covered in the sources, the comprehensive notes below incorporate standard medical knowledge from outside the given text to provide a complete exam-ready answer, which you may want to independently verify.)*

### **Coarctation of the Aorta**

**Definition**
Coarctation of the aorta is a localized congenital narrowing or constriction of the aorta that restricts blood flow to the lower body and results in a severe pressure gradient across the defect. It is one of the major forms of obstructive congenital heart disease. 

**Epidemiology and Associations**
*   **Incidence:** Accounts for approximately 5–7% of all [[congenital heart diseases]].
*   **Gender Bias:** It is twice as common in males as in females.
*   **Genetic Associations:** Strongly associated with [[Turner syndrome]] (45,X), where it represents a frequent and severe cardiovascular complication.
*   **Associated Cardiac Lesions:** Often coexists with a bicuspid aortic valve, [[ventricular septal defect]] (VSD), or [[patent ductus arteriosus]] (PDA).

> [!warning] Diagram Alert
> Illustration showing the narrowing of the aorta relative to the ductus arteriosus and ligamentum arteriosum, highlighting the structural difference between preductal (infantile) and postductal (adult) forms

**Classification**
Coarctation is classically divided into two main morphological forms based on the anatomical location of the narrowing relative to the ductus arteriosus:

| Feature | Infantile (Preductal) Form | Adult (Postductal) Form |
| :--- | :--- | :--- |
| **Location of Narrowing** | Proximal to the ductus arteriosus | Distal to the ligamentum arteriosum |
| **Ductus Arteriosus** | Usually remains patent (PDA) | Usually closed (forming ligamentum arteriosum) |
| **Aortic Arch** | Often shows tubular hypoplasia | Usually normal arch size |
| **Collateral Circulation** | Poorly developed | Well-developed (e.g., enlarged intercostal arteries) |
| **Clinical Presentation** | Early in infancy (cyanosis restricted to lower half of body) | Usually asymptomatic until adulthood |

**Pathophysiology and Morphology**
*   **Gross Appearance:** The external surface of the aorta displays a localized concavity or indentation. Internally, there is an eccentric fibrous ridge projecting into the arterial lumen, consisting of thickened tunica media and hyperplastic intima.
*   **Myocardial Changes:** The increased resistance to left ventricular ejection leads to severe compensatory left ventricular hypertrophy.
*   **Vascular Changes:** In the postductal form, extensive collateral circulation develops primarily through the internal mammary arteries and intercostal arteries to bypass the obstruction, leading to visible dilation and tortuosity of these vessels.

**Clinical Features**
*   **Upper Extremity Hypertension:** Elevated blood pressure in the arms and head due to poor distal perfusion and subsequent activation of the [[renin-angiotensin-aldosterone system]] (RAAS).
*   **Lower Extremity Hypotension:** Weak, delayed, or absent femoral and pedal pulses (*radio-femoral delay*). Lower extremities may be cold and exhibit claudication during exertion.
*   **Cardiac Auscultation:** A harsh systolic murmur is often heard over the precordium and back.

**Radiological Findings**
*   **Rib Notching:** Chest X-ray classically shows notching of the inferior borders of the ribs (usually the 3rd to 8th ribs) due to pressure erosion from dilated, pulsatile intercostal arteries.
*   **"3" Sign:** The aortic knob, the coarctation site, and the post-stenotic dilation can create a radiographic silhouette resembling the number "3" on a chest X-ray.

**Complications**
If left untreated, coarctation of the aorta can lead to severe, life-threatening complications:
*   **Cardiac:** Congestive heart failure and left ventricular failure.
*   **Vascular:** [[Aortic dissection]], aortic rupture, or formation of a mycotic aneurysm.
*   **Infectious:** [[Infective endocarditis]] or endarteritis at the site of the narrowing or an associated bicuspid valve.
*   **Neurological:** High incidence of berry aneurysms in the [[Circle of Willis]], which can rupture and cause a fatal [[subarachnoid hemorrhage]].

**Mnemonic to Remember Associations:**
*   **COARC**: **C**ollaterals (rib notching), **O**bstructive disease, **A**ortic bicuspid valve, **R**adio-femoral delay, **C**ongenital anomaly (Turner syndrome).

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
