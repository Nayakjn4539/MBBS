---
status: pending
tags: []
subject: Radiology
topic: Nuclear Medicine And Pet
up: 197
---

# 18F-FDG PET Imaging

# 18F-FDG PET Imaging: Core Concepts and Physics

**18F-FDG (18-Fluoro-deoxy-glucose)** is a radioactive analog of glucose and is the most widely utilized radiopharmaceutical in Positron Emission Tomography (PET) imaging. 

*   **Half-Life**: 110 minutes.
*   **Production**: Synthesized inside a cyclotron.

### Mechanism of Action: The Warburg Effect
Malignant cells have an exceptionally high metabolic demand and massively overexpress GLUT-1 transporters on their cell membranes. Even in the presence of adequate oxygen, cancer cells preferentially undergo *aerobic glycolysis*, converting pyruvate into lactate. This is done to rapidly generate the metabolic intermediates required for aggressive cell division, a phenomenon termed the **Warburg Effect**. 

Because these tumors are highly "glucose hungry," they rapidly take up the injected 18F-FDG. However, normal glucose metabolism is halted; FDG is phosphorylated into FDG-6-phosphate but cannot proceed further down the glycolytic pathway, trapping the radioactive tracer directly inside the malignant cells.

### Image Formation
*   **Positron Emission**: The unstable 18F isotope decays by emitting a positron (a positively charged electron).
*   **Annihilation Reaction**: When this emitted positron travels a short distance (approx. 2 mm) and collides with an electron in the patient's tissue, their masses are completely converted into energy. 
*   **Coincidence Imaging**: This annihilation releases exactly **two gamma photons of 511 keV each**, traveling in perfectly opposite directions (180 degrees apart).
*   **Detection**: A ring of specialized scintillation detectors (like Bismuth germanate crystals) captures these simultaneous photons via a principle called **Annihilation Coincidence Detection (ACD)**. The scanner uses this data to build a functional and metabolic map of the body, where areas of high FDG uptake appear distinctly dark on traditional films or as "hot spots" on color monitors.

# Patient Preparation Protocol

Strict preparation is necessary to prevent altered biodistribution of the tracer.

*   **Fasting**: The patient must undergo overnight fasting for 6 to 12 hours prior to the scan.
*   **Glycemic Control**: Blood sugar levels must be strictly maintained below 150-200 mg/dL. Severe hyperglycemia leads to competitive inhibition, where excess endogenous glucose outcompetes the FDG tracer for cellular uptake, leading to a false-negative scan. 
*   **Resting State**: The patient should avoid strenuous exercise 24 hours prior to the study. After injection, the patient must lie completely still and avoid talking for 45 to 60 minutes to prevent physiological tracer uptake in the skeletal muscles and vocal cords. 
*   **Voiding**: Because the tracer is renally excreted, the patient must empty their bladder immediately before scanning to reduce radiation dose to the pelvis and prevent artifactual obscuration of pelvic structures.

# Normal Physiological Distribution

FDG naturally accumulates anywhere glucose is actively utilized or excreted. You will universally see normal uptake in:
*   **High Uptake**: Brain, myocardium, liver, spleen, kidneys, urinary bladder, and gastrointestinal tract.
*   **Variable Uptake**: Salivary glands, thyroid, thymus, breast, bone marrow, lymphoid tissues, and reproductive organs (such as the endometrium during menstruation or ovaries during ovulation). 

# Clinical Applications

### Oncology 
*   **Tumor Staging**: FDG-PET is incredibly accurate for initial staging. It can detect metabolically active metastatic deposits in lymph nodes that are otherwise completely normal in size on a CT or MRI.
*   **Treatment Response**: It is the investigation of choice for assessing therapeutic response in metastasis. A rapid and sharp decrease in tracer uptake after 1-2 cycles of chemotherapy is a highly reliable predictor of clinical response.
*   **Recurrence vs. Fibrosis**: Post-surgical scarring or post-radiation fibrosis looks anatomically identical to recurrent tumors on CT. PET easily differentiates the two, as recurrent malignancy will intensely take up FDG, while mature fibrotic scar tissue will remain inactive.

### Neurology
*   **Dementia**: Helps in mapping functional deficits in Alzheimer's and Parkinson's disease.
*   **Epilepsy**: Used during the *inter-ictal* phase (between seizures) to localize epileptogenic foci before surgical resection. 

### Cardiology
*   **Myocardial Viability**: Gold standard for identifying "hibernating myocardium." It demonstrates the characteristic metabolic shift in ischemic but viable cardiac tissue from fatty acid metabolism to glucose metabolism.

# Diagnostic Pitfalls 

Not all hot spots are cancer, and not all cancers are hot. 

### False Positives (Non-Malignant Uptake)
Any hypermetabolic state can mimic malignancy.
*   **Infections and Granulomas**: Tuberculosis, Sarcoidosis, Cryptococcosis, Pneumocystis pneumonia (PCP), and active abscesses (which may show a "donut sign").
*   **Inflammatory/Reactive Conditions**: Reactive bone marrow (e.g., from anemia or GCSF therapy), active inflammatory arthropathy, and Paget's disease.
*   **Brown Adipose Tissue**: Symmetrical uptake in the neck and shoulders due to cold-induced thermogenesis. *Clinical Pearl: This can be pharmaceutically reduced by administering Benzodiazepines*.
*   **Benign Tumors**: Warthin tumors of the parotid, uterine fibroids, adrenal adenomas, and pituitary adenomas.

### False Negatives (Malignancies with Poor FDG Avidity)
Some tumors possess slow proliferation rates, utilize alternate metabolic pathways, or lack cellular density, causing them to be missed on a standard PET scan. 

*Mnemonic to remember poor FDG-avid tumors: **M**y **P**ET **C**an **H**ardly **R**ecognize **W**ell-differentiated tumors*
*   **M** - **M**ucinous adenocarcinomas / **M**ALT Lymphomas.
*   **P** - **P**rostate cancer / Early **P**ancreatic cancer.
*   **C** - **C**arcinoid tumors (typical/slow-growing).
*   **H** - **H**epatocellular Carcinoma (HCC) - up to 50% show no uptake.
*   **R** - **R**enal Cell Carcinoma (RCC).
*   **W** - **W**ell-differentiated neuroendocrine and thyroid malignancies.

*(Note: Lesions smaller than 1 cm also yield false negatives due to the limited spatial resolution of the gamma cameras.)*

# Quantification and Artifacts

### Standardized Uptake Value (SUV)
To objectively track disease progression or response to therapy, an absolute value is calculated by the software. 
*   **Formula**: SUV = Tissue FDG uptake / (Injected dose / Patient weight).
*   A decreasing SUV on serial imaging strongly suggests a positive response to treatment.

### Common PET-CT Artifacts
Because modern imaging fuses the functional PET with the anatomical CT, unique artifacts can occur:

| Artifact Type | Pathophysiology & Imaging Appearance |
| :--- | :--- |
| **Motion Artifact** | Caused by patient respiration or movement between the CT and PET acquisitions. Commonly causes the dome of the liver or spleen to appear misaligned or "floating" above the diaphragm on the fused images. |
| **Metallic Artifact** | Implants with extremely high radiodensity (like cardiac pacemakers or prostheses) heavily distort the CT X-rays. The computer algorithm overcorrects for this attenuation, falsely creating bright "hot spots" along the metallic leads on the PET image. <br><br> *Solution: Review the non-attenuation corrected images to confirm the absence of true uptake*. |
| **Truncation Artifact** | Appears as dark craniocaudal lines. Occurs when a patient's arms or broad shoulders fall outside the narrow 50 cm field of view of the CT scanner. The tissues outside this field are completely missed by the CT attenuation correction algorithm. |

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
