---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 37
---

# Classify acute events following immunization. Describe the steps

### Classification of Acute Events Following Immunization (AEFI)

An Adverse Event Following Immunization (AEFI) is any untoward medical occurrence that follows immunization, which does not necessarily have a causal relationship with the usage of the vaccine. According to the revised CIOMS and WHO guidelines, AEFIs are classified into five cause-specific categories.

| Category | Description | Classic Example |
| :--- | :--- | :--- |
| **Vaccine product-related reaction** | An event caused or precipitated by a vaccine due to one or more of its inherent properties. | Extensive limb swelling following DTP vaccination. |
| **Vaccine quality defect-related reaction** | An event caused by a defect in the vaccine product during the manufacturing process, including its administration device. | Cases of paralytic polio resulting from a manufacturer's failure to completely inactivate a lot of Inactivated Polio Vaccine (IPV). |
| **Immunization error-related reaction** | An event caused by inappropriate vaccine handling, prescribing, or administration. By nature, these are preventable. | Transmission of infection (e.g., Hepatitis C or abscesses) by using a contaminated multidose vial or non-sterile syringe. |
| **Immunization anxiety-related reaction** | An event arising from stress or anxiety about the immunization process itself, rather than the vaccine content. | Vasovagal syncope (fainting) or breath-holding spells in a young child during or following vaccination. |
| **Coincidental event** | An event caused by something other than the vaccine product, error, or anxiety. It is purely a chance temporal association. | A fever occurring at the time of the vaccination that is later diagnosed to be caused by underlying malaria. |

*Note: An **Unknown** category is utilized when the cause of the event cannot be determined after excluding all other possible causes.*

**Mnemonic for AEFI Classification:**
**<u>V</u>**ery **<u>V</u>**ast **<u>E</u>**rrors **<u>A</u>**re **<u>C</u>**oincidental
*   **V** = **V**accine product-related
*   **V** = **V**accine quality defect
*   **E** = **E**rror-related (Immunization)
*   **A** = **A**nxiety-related (Immunization stress)
*   **C** = **C**oincidental

---

### Steps in the Investigation of an AEFI

An epidemiological investigation must be launched immediately upon receiving an AEFI report to pinpoint the cause, especially to rule out programmatic errors. The investigation follows a standard step-by-step approach:

**1. Confirm the Information in the Report**
*   Obtain the patient's medical file or clinical record.
*   Check and verify the details about the patient and the specific event.
*   Identify any other cases that need to be included to determine if this is an isolated event or part of a cluster.

**2. Investigate and Collect Data**
*   *About the patient:* Note the immunization history, previous medical history (including prior similar reactions or allergies), and family history.
*   *About the event:* Document the clinical description, relevant laboratory results, diagnosis, treatment given, hospitalization status, and final outcome.
*   *About the suspected vaccine(s):* Check shipping conditions, present storage conditions, the status of the Vaccine Vial Monitor (VVM), temperature records of the refrigerator, and the vaccine's origins.
*   *About other people:* Determine if others received the same vaccine and developed illness, or if unvaccinated people in the community have similar illnesses (to rule out coincidental community outbreaks).

**3. Assess the Service**
*   *By asking questions:* Enquire about vaccine and diluent storage, the reconstitution process (and the time kept), sterilization of syringes/needles, and the training and supervision of the vaccinators.
*   *By observing the service in action:* Inspect the refrigerator for unauthorized drugs (to rule out wrong ampoule use), observe immunization procedures (drawing up vaccine, injection technique), and look for contaminated or expired open vials.

**4. Formulate a Working Hypothesis**
*   Based on the collected data, formulate a solid working hypothesis regarding the likely or possible cause(s) of the adverse event.

**5. Test the Working Hypothesis**
*   Check if the case distribution geographically or temporally matches the working hypothesis.
*   Send samples for laboratory testing *only* if it helps confirm the hypothesis (e.g., testing the vaccine for sterility/adjuvants, or testing needles/syringes for contamination). *Never request lab tests as a routine before formulating a clear hypothesis*.

**6. Conclude the Investigation**
*   Reach a definitive conclusion on the cause of the AEFI.
*   Complete the standard AEFI Investigation Form.
*   Take immediate corrective actions and recommend further actions to optimize best practices and prevent future recurrences.

**Mnemonic for AEFI Investigation Steps:**
**<u>C</u>**ats **<u>I</u>**n **<u>A</u>**sia **<u>F</u>**ind **<u>T</u>**asty **<u>C</u>**hickens
*   **C** = **C**onfirm information
*   **I** = **I**nvestigate and collect data
*   **A** = **A**ssess the service
*   **F** = **F**ormulate a hypothesis
*   **T** = **T**est the hypothesis
*   **C** = **C**onclude investigation

---

### Clinical Relevance
AEFIs—particularly when mismanaged—represent a massive threat to the credibility of any national immunization program. Differentiating a true vaccine reaction from an immunization error is lifesaving. For instance, *Toxic Shock Syndrome (TSS)* can occur when a freeze-dried vaccine like Measles is reconstituted and used beyond 4 hours, becoming contaminated with *Staphylococcus aureus*. Proper investigation prevents such fatal programmatic errors from recurring and helps maintain community trust in life-saving vaccines.

> [!warning] Diagram Alert
> Flowchart depicting the 6 sequential steps of an AEFI investigation, starting from "Confirm" down to "Conclude", highlighting the feedback loop for corrective public health action.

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
