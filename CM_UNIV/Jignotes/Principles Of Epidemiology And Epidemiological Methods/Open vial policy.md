---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 43
---

# Open vial policy

### **Open Vial Policy (2015)**

The **Open Vial Policy** allows the reuse of partially used multi-dose vials of applicable vaccines under the Universal Immunization Programme (UIP) in subsequent sessions (both fixed and outreach) for up to **four weeks (28 days)**, subject to meeting specific strict conditions. The primary goal of this policy is to drastically reduce vaccine wastage.

#### **Applicability of the Policy**

The policy distinguishes vaccines into two distinct groups based on their stability and formulation (e.g., whether they contain preservatives or are lyophilized). 

| **Applicable Vaccines (Can be reused up to 28 days)** | **Non-Applicable Vaccines (Must be discarded within 4-6 hours)** |
| :--- | :--- |
| DPT (Diphtheria, Pertussis, Tetanus) | BCG |
| TT / Td (Tetanus Toxoid) | Measles / MR / MMR |
| Hepatitis B | Japanese Encephalitis (JE) |
| Oral Polio Vaccine (OPV) | Rotavirus vaccine |
| Liquid Pentavalent Vaccine | |
| Inactivated Polio Vaccine (IPV) | |
| Pneumococcal Conjugate Vaccine (PCV) | |

**💡 Mnemonic to remember the EXCEPTIONS (Vaccines NOT covered by Open Vial Policy):**
***"B**oys **M**ake **R**eally **J**uicy **R**oasts!"*
*   **B** = **B**CG
*   **M** = **M**easles 
*   **R** = **R**ubella / MR 
*   **J** = **J**E (Japanese Encephalitis)
*   **R** = **R**otavirus

#### **Mandatory Conditions for Reuse**
For an opened vaccine vial to be eligible for reuse in a subsequent session up to 28 days later, **ALL** of the following conditions must be strictly met:

1.  **Expiry Date:** The expiry date printed on the vial has not passed.
2.  **VVM Status:** The Vaccine Vial Monitor (VVM) is intact and has *not* reached the discard point (i.e., the inner square must remain lighter than the outer circle).
3.  **Cold Chain Maintenance:** The vaccines have been stored strictly under appropriate temperature ranges (+2°C to +8°C) both during transportation and storage at the cold chain point.
4.  **No Submersion:** The vaccine vial septum has never been submerged in water (e.g., in melted ice water accumulated inside a vaccine carrier), as this highly increases the risk of contamination.
5.  **Aseptic Technique:** Strict aseptic procedures have been used to withdraw all previous doses.
6.  **Labeling:** All open vials must have the exact *date and time of opening* recorded on them.

#### **Important Handling Protocols**
*   **At the end of the immunization session:** All open vials should be returned to the Cold Chain Point and appropriately segregated into reusable and non-reusable vials.
*   **Disposal of Non-Reusable Vials:** All open vials of BCG, Measles, and JE must be destroyed after 4 hours, or before the next session, whichever is earlier. 
*   **Transportation:** All vials (open or unopened) should be transported safely inside a zipper bag in the vaccine carrier to prevent them from coming into direct contact with water or condensation.
*   **In Case of an AEFI (Adverse Event Following Immunization):** If an AEFI is reported, all open vials (both usable and non-usable) should *not* be discarded or used. They must be stored under proper cold chain conditions until the investigation is fully completed.

> [!warning] Diagram Alert
> Flowchart depicting the step-by-step decision-making process for the Open Vial Policy. It starts with an "Opened Vaccine Vial" and branches into "Applicable Vaccine" vs "Non-Applicable Vaccine". The "Applicable" branch lists the 6 check-conditions (VVM, Expiry, Cold Chain, etc.). If all conditions equal "YES", it leads to "Reuse up to 28 days". If any equal "NO", it leads to "Discard". The "Non-Applicable" branch leads directly to "Discard within 4 hours or end of session".

#### **Clinical Relevance**
By implementing the Open Vial Policy, healthcare systems significantly reduce the wastage of expensive multi-dose vaccines like Pentavalent, PCV, and IPV. However, extreme caution must be exercised with live lyophilized (freeze-dried) vaccines like BCG and Measles; because these vaccines lack preservatives, keeping them beyond 4 to 6 hours after reconstitution turns them into a rich medium for bacterial growth, which can lead to fatal conditions like Toxic Shock Syndrome (TSS).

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
