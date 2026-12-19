---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 52
---

# Adverse events following immunization and its investigations

### **Adverse Events Following Immunization (AEFI)**

An **Adverse Event Following Immunization (AEFI)** is defined as any untoward medical occurrence which follows immunization and which does not necessarily have a causal relationship with the usage of the vaccine. The adverse event may be any unfavorable or unintended sign, abnormal laboratory finding, symptom, or disease. 

#### **Classification of AEFIs (CIOMS & WHO Guidelines)**
AEFIs are classified into five cause-specific categories to easily differentiate the nature of the reaction:

**Mnemonic:** ***P**enguins **Q**uack **E**xtra **A**nnoyingly **C**onstantly*
*   **P**roduct-related
*   **Q**uality defect-related
*   **E**rror-related
*   **A**nxiety-related
*   **C**oincidental

| Category | Definition | Classic Example |
| :--- | :--- | :--- |
| **1. Vaccine Product-Related Reaction** | Caused or precipitated by inherent properties of the vaccine product itself. | Extensive limb swelling following DTP vaccination. |
| **2. Vaccine Quality Defect-Related Reaction** | Caused by a defect in the vaccine product or its administration device provided by the manufacturer. | Incomplete inactivation of inactivated polio vaccine leading to paralytic polio. |
| **3. Immunization Error-Related Reaction** | Caused by inappropriate vaccine handling, prescribing, or administration. **Highly preventable.** | Transmission of infection (Toxic Shock Syndrome) by a contaminated multidose vial. |
| **4. Immunization Anxiety-Related Reaction** | Arising from anxiety or fear about the immunization process, rather than the vaccine. | Vasovagal syncope (fainting) in an adolescent during or immediately following vaccination. |
| **5. Coincidental Event** | Caused by something else entirely. Just a chance temporal association with the vaccine. | Fever occurring right after vaccination that is actually caused by underlying Malaria. |

#### **Clinical Spectrum of Vaccine Reactions**

**1. Common, Minor Reactions**
These are part of the normal immune response and generally settle on their own.
*   **Local reactions:** Pain, swelling, and redness (Seen in up to 50% with DTP).
*   **Systemic reactions:** Mild fever, irritability, malaise, and loss of appetite.

**2. Rare, Severe Reactions**
Serious AEFIs are life-threatening, result in hospitalization, cause persistent disability, or cause death. 
*   **Vaccine Associated Paralytic Poliomyelitis (VAPP):** Linked to OPV (approx. 1 in 2.7 million doses).
*   **Toxic Shock Syndrome (TSS):** Associated with unsterile reconstitution of Measles/MMR vaccines.
*   **Intussusception:** Linked to Rotavirus vaccine.
*   **Hypotonic Hypo-responsive Episode (HHE) / Inconsolable crying:** Linked to the whole-cell Pertussis component of the DPT vaccine.
*   **Anaphylaxis:** Can occur with Hepatitis B or any other vaccine. 

---

### **Investigation of an AEFI**

An AEFI investigation follows standard epidemiological principles. The primary goal is to pinpoint the exact cause (especially programmatic errors) and take corrective actions. 

> [!warning] Diagram Alert
> Flowchart demonstrating the algorithm for identifying the cause of an AEFI cluster—differentiating between Programme Error, Vaccine Quality Defect, Coincidental Event, and Vaccine Product-Related Reaction.

#### **Steps in an AEFI Investigation**

**Mnemonic:** ***C**ats **I**n **A**frica **F**requently **T**est **C**laws*

**1. Confirm the Event**
*   Obtain the patient's medical file and clinical records.
*   Check the details about the patient and verify the diagnosis.
*   Identify if there are any other similar cases needing investigation (Cluster formation).

**2. Investigate and Collect Data**
*   **About the Patient:** Immunization history, past medical history, family history of allergies.
*   **About the Event:** Time of onset, clinical description, treatment given, laboratory results, and outcome (hospitalization/death).
*   **About the Suspected Vaccine:** Check the Vaccine Vial Monitor (VVM) status, temperature records of the Ice Lined Refrigerator (ILR), storage conditions, and expiry date.
*   **About Other People:** Find out if others received the same vaccine lot and if they developed similar illness.

**3. Assess the Service (The Immunization Clinic)**
*   **Ask:** Check for vaccine storage (open vials), diluent storage, reconstitution time (Measles must be discarded 4 hours post-reconstitution), and use of auto-disable (AD) syringes. 
*   **Observe:** Look at the refrigerator (are other drugs stored next to vaccines?), observe the vaccination procedure, reconstitution technique, and disposal of vials. 

**4. Formulate a Working Hypothesis**
*   Based on data collected, formulate a logical hypothesis regarding the likely/possible cause of the AEFI (e.g., Program error vs. Coincidental).

**5. Test the Working Hypothesis**
*   Verify if the case distribution matches the hypothesis.
*   *Laboratory Testing:* Send the suspected vaccine for sterility/chemical testing, diluent for composition, and syringes for sterility (only request tests on clear suspicion, not as a blind routine).

**6. Conclude Investigation**
*   Reach a firm conclusion on the cause of the AEFI.
*   Complete the standard AEFI Investigation Form.
*   Implement corrective actions and recommend further preventive measures (e.g., retraining health workers on cold chain and safe injection practices).

---

*CLINICAL RELEVANCE* 
**Differentiating Anaphylaxis vs. Fainting (Immunization Stress-Related Response):**
It is highly critical for a medical officer to immediately differentiate between an anxiety-induced fainting attack and a severe anaphylactic reaction at the vaccination site to prevent mortality.
*   **Fainting:** Features *bradycardia*, normal or shallow breathing, transient loss of consciousness, and *rapid reversal by placing the patient in a supine position*. 
*   **Anaphylaxis:** Features *tachycardia*, hypotension, difficulty in breathing (wheezing/stridor), generalized erythema/urticaria, and *is NOT reversed by a supine position*. Requires an immediate intramuscular Adrenaline injection (1:1000).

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
