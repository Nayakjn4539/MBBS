---
status: pending
tags: []
subject: Pediatrics
topic: Kidney And Urinary Tract Disorders
up: 381
---
# **Antenatal Hydronephrosis**
Antenatal hydronephrosis (ANH) refers to the dilatation of the fetal renal pelvis and/or calyces, typically detected during routine prenatal [[ultrasonography]] (around 18-20 weeks of gestation). It is one of the most common congenital abnormalities of the kidney and urinary tract (CAKUT).
#### **Etiology and Differential Diagnosis**
The causes range from benign physiological dilatation to severe obstructive uropathies. 
*   **Transient / Physiological Dilatation**: Accounts for 50-70% of cases. It is benign and resolves spontaneously by birth or during early childhood without causing kidney damage.
*   **Pelviureteric junction obstruction (PUJO)**: The most common pathological cause (10-30%).
*   **[[Vesicoureteric reflux]] (VUR)**: Retrograde flow of urine from the bladder into the upper urinary tract (10-20%).
*   **Vesicoureteric junction obstruction (VUJO)** / **Primary megaureter**: (5-10%).
*   **Multicystic dysplastic kidney (MCDK)**: Non-functioning kidney with multiple non-communicating cysts.
*   **Posterior urethral valves (PUV)**: Critical cause in males (1-5%). Causes bilateral hydroureteronephrosis, a thick-walled [[urinary bladder]], and potentially lethal [[oligohydramnios]].
*   **Duplex collecting system** and **[[Paediatric urology#Ureterocele|Ureterocele]]**.

*Mnemonic to remember common pathological causes of ANH:* **VUR PUP**
**V** - **Vesicoureteric reflux**
**U** - **Ureterovesical junction obstruction**
**R** - **Renal duplication** (Duplex system)
**P** - **Pelviureteric junction obstruction**
**U** - **Ureterocele**
**P** - **Posterior urethral valves**

#### **Antenatal Assessment and Prognostic Factors**
*   **Anteroposterior diameter (APD)** of the renal pelvis: Used to grade severity.
*   **Amniotic fluid volume**: Oligohydramnios is a red flag indicating severely decreased fetal urine output, which can lead to pulmonary hypoplasia (Potter sequence).
*   **Laterality**: Bilateral involvement is highly suspicious for lower urinary tract obstruction (LUTO), such as posterior urethral valves.
*   **Bladder appearance**: A distended, thick-walled, or non-emptying bladder suggests LUTO.

#### **Postnatal Evaluation Algorithm**
Proper timing of postnatal imaging is critical. **Avoid ultrasound in the first 48 hours** (unless a severe obstruction like PUV is suspected), because physiological neonatal dehydration and low glomerular filtration rate can underestimate the degree of dilatation.

> [!warning] Diagram Alert
> Flowchart for the postnatal evaluation and management of antenatally detected hydronephrosis based on UTD classification

**1. Postnatal Ultrasound**
*   *Timing*: Perform initial scan between **day 3 and day 7** of life; repeat at **4 to 6 weeks**.
*   *Grading*: Classified using the **Urinary Tract Dilation classification (UTD)** system:
    *   **UTD P0** (Normal): APD < 10 mm, no calyceal dilatation. *Action: No further intervention.*
    *   **UTD P1** (Low risk): APD 10-15 mm, isolated pelvic dilatation. *Action: Serial USG follow-up every 3-12 months until resolution.*
    *   **UTD P2** (Intermediate risk): APD $\ge$ 15 mm or peripheral calyceal dilatation. 
    *   **UTD P3** (High risk): APD $\ge$ 10 mm with parenchymal thinning, abnormal echogenicity, ureteral dilatation, or an abnormal bladder. 

**2. Micturating Cystourethrography (MCUG)**
*   *Indications*: UTD P2 or P3, bilateral hydronephrosis, dilated ureter, abnormal bladder, or antenatal oligohydramnios.
*   *Timing*: Usually performed early (<48 hours) if lower urinary tract obstruction (e.g., PUV) is suspected. Otherwise, done at a later date when urine is sterile to rule out vesicoureteric reflux.

**3. Radionuclide Renography (DTPA scan or MAG3 scan)**
*   *Indications*: To evaluate for obstructive uropathy (e.g., pelviureteric junction obstruction) and to calculate split/differential renal function. 
*   *Timing*: Performed at **4-6 weeks** of age when neonatal renal maturation has occurred. 
*   *Interpretation*: Evaluates whether the drainage is obstructive vs. non-obstructive and checks if the affected kidney contributes < 40% to total glomerular filtration rate.

#### **Management Strategy**

**1. Medical Management and Observation**
*   **Observation**: Over 50-70% of ANH cases (mild-to-moderate) resolve spontaneously by 2-5 years of age. Follow up with serial ultrasounds to ensure the APD is not increasing and renal parenchymal growth is adequate.
*   **Antibiotic Prophylaxis**: Low-dose antibiotics (e.g., Cephalexin or [[Amoxicillin]] in neonates) are started at birth for severe dilatation (UTD P2/P3), suspected vesicoureteric reflux, or lower urinary tract obstruction to prevent [[Treatment of Urinary Tract Infections|urinary tract infections]] (UTI) and subsequent renal scarring while awaiting definitive imaging. 

**2. Surgical Intervention**
Surgery is reserved for obstructive lesions or severe reflux causing renal damage.
*   **Pyeloplasty** (e.g., Anderson-Hynes procedure) for pelviureteric junction obstruction. *Indications include:*
    *   Differential renal function < 40% on initial scan.
    *   A progressive drop of > 10% in differential renal function on follow-up.
    *   Worsening APD (> 20 mm).
    *   Development of symptoms (recurrent urinary tract infections, palpable mass, or pain).
*   **Endoscopic Valve Fulguration** for posterior urethral valves. Immediate postnatal catheterization is required to decompress the bladder prior to surgery.
*   **Ureteric Reimplantation** for high-grade vesicoureteric reflux failing medical management.

#### **Prognosis and Follow-Up**
*   Parents must be extensively counseled regarding the risk of urinary tract infections and instructed to report immediately if the child develops unexplained fever, poor feeding, or failure to thrive.
*   Long-term monitoring of [[blood pressure]], [[Renal Function Tests|renal function]], and somatic growth is necessary for children with persistent urinary tract dilatation or single functioning kidneys.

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
