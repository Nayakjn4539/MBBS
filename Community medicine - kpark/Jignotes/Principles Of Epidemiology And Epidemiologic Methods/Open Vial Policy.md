---
status: Done
tags: []
subject:
topic:
up: 31.2
Date: 2026-02-06
Time: 22:38
---
 
# Open Vial Policy (OVP)

The **Open Vial Policy** is a set of guidelines introduced by the Government of India under the [[Immunization Schedule|Universal Immunization Programme (UIP)]] to reduce vaccine wastage while ensuring safety. It allows health workers to use opened vials of certain multi-dose vaccines in subsequent immunization sessions (up to **28 days**), provided specific conditions are met.

---

### **1. Categorization of Vaccines**

For the purpose of OVP, vaccines are divided into two categories:

#### **A. Vaccines Under Open Vial Policy (Reusable)**

These are generally liquid vaccines containing preservatives. They can be used for up to **4 weeks (28 days)** after opening.

- [[DPT vaccine]]
- [[Tetanus (General and Neonatal)|Tetanus Toxoid]] (TT) / Td
- [[Hepatitis B vaccine]]
- [[Poliomyelitis|Oral Polio Vaccine]] (OPV)
- Liquid [[Pentavalent Vaccine]]
- [[Poliomyelitis vaccine\|Inactivated Polio Vaccine]] (IPV)
- Pneumococcal Conjugate Vaccine (PCV)

#### **B. Vaccines NOT Under Open Vial Policy (Non-Reusable)**

These are typically **reconstituted vaccines** (lyophilized/freeze-dried) that do not contain preservatives. Once reconstituted, they carry a high risk of contamination and Toxic Shock Syndrome (TSS).

- **BCG**
- **Measles / MR** (Measles-Rubella)
- **Japanese Encephalitis (JE)**
- **Rotavirus**
- **COVID-19 Vaccines**

> **Mnemonic to remember vaccines NOT under OVP:** **"MERa ROTA BeChara COVID JEja"**
> 
> - **MERa** - **M**easles / **M**R / **M**MR
> - **ROTA** - **Rota**virus
> - **BeChara** - **BC**G
> - **COVID** - **COVID**-19 vaccines
> - **JEja** - **JE** (Japanese Encephalitis)

---

### **2. Conditions for Reuse (Standard Operating Procedures)**

An opened vial of an applicable vaccine can be used in subsequent sessions **ONLY** if **ALL** the following criteria are met:

1. **Expiry Date:** The expiry date has not passed.
2. **Cold Chain:** The vaccine has been stored strictly under appropriate cold chain conditions (usually +2°C to +8°C).
3. **VVM Status:** The Vaccine Vial Monitor (VVM) has **not** reached the discard point (i.e., the inner square is lighter than the outer circle).
4. **Aseptic Technique:** Prophylactic aseptic techniques have been used to withdraw doses.
5. **Septum Integrity:** The vaccine vial septum has **not been submerged in water** (e.g., melted ice water in a vaccine carrier).

---

### **3. Contraindications: When to Discard**

Even if a vaccine falls under OVP, it must be discarded immediately if:

- The **VVM** has reached the discard point (Square matches or is darker than the circle).
- The vial septum has been **submerged in water** or is contaminated.
- The vaccine is frozen (for freeze-sensitive vaccines like DPT, Hep B, IPV, PCV) — confirmed by the **Shake Test**.
- There is any visible particulate matter or change in appearance.
- **AEFI Protocol:** If a specific vial is suspected to be involved in an Adverse Event Following Immunization (AEFI), it should never be reused. It must be kept separately for investigation.

---

### **4. Time Limits for Reconstituted Vaccines**

Vaccines that are **NOT** under OVP must be discarded after a specific time following reconstitution or at the end of the session, whichever is earlier.

|Vaccine|Maximum Usage Time After Reconstitution|
|:--|:--|
|**BCG**|4 hours (some guidelines say end of session)|
|**Measles / MR**|4 hours|
|**Japanese Encephalitis (JE)**|2 hours|
|**Rotavirus**|Immediate / End of session|

_(Note: The exact hours may vary slightly based on specific manufacturer guidelines, but the general rule for exams is 4 hours for BCG/Measles and 2 hours for JE)._

---

### **5. VVM Location and Policy**

The location of the Vaccine Vial Monitor often indicates applicability:

- **VVM on the Label:** Usually implies the vaccine can be reused (Applicable for OVP).
- **VVM on the Cap/Neck:** Usually implies the vaccine cannot be reused once opened (discard after session).

_Exception:_ Even if VVM is on the label, reconstituted vaccines (like BCG/Measles) are **NEVER** reused in subsequent sessions.

---

### **6. Steps at the End of an Immunization Session**

1. **Segregate Vials:** Separate the opened vials into "Reusable" (OVP applicable) and "Non-reusable" (Reconstituted).
2. **Discard:** Immediately discard all open vials of BCG, Measles, JE, and Rotavirus.
3. **Inspect:** Check VVM and expiry of OVP-applicable vials.
4. **Return:** Return usable open vials to the Ice Lined Refrigerator (ILR).
5. **Marking:** Ideally, these vials should be marked or placed in a specific box ("Returned Unused") to be used **FIRST** in the next session (FIFO - First In, First Out).

---

### **Clinical Relevance**

- **Wastage Rate:** OVP significantly reduces the wastage of expensive vaccines (like IPV and Pentavalent).
- **Safety:** Strict adherence prevents **Toxic Shock Syndrome** (caused by _Staphylococcus aureus_ contamination in reconstituted vaccines) and **Sepsis**.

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
