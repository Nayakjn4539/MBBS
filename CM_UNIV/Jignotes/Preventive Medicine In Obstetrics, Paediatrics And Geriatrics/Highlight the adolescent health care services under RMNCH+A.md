---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 331
---

# Highlight the adolescent health care services under RMNCH+A

### **Adolescent Health Care Services Under the RMNCH+A Strategy**

The RMNCH+A strategy integrates **A**dolescence as a distinct and critical life stage, recognizing that linking child survival and maternal health to reproductive health and family planning efforts must begin early. The framework focuses on delivering a continuum of care through high-impact interventions.

#### **1. High-Impact Interventions (The 5x5 Matrix)**
The RMNCH+A 5x5 matrix identifies five high-impact interventions specifically targeted at the adolescent age group (10–19 years):
1. **Address teenage pregnancy** and increase contraceptive prevalence in adolescents.
2. **Introduce community-based services** through peer educators.
3. **Strengthen ARSH** (Adolescent Reproductive and Sexual Health) clinics.
4. **Roll out National Iron Plus Initiative** including weekly IFA (Iron and Folic Acid) supplementation.
5. **Promote menstrual hygiene**.

#### **2. Priority Programmes and Services**

**A. Adolescent Reproductive and Sexual Health (ARSH) Programme**
ARSH focuses on reorganizing the public health system to meet the specific service needs of adolescents (both married and unmarried, girls and boys).
*   **Adolescent Friendly Health Clinics (AFHCs):** Provide routine check-ups, contraceptive provision, management of menstrual problems, and RTI/STI detection and management.
*   **Facility-based Counselling:** Dedicated counsellors provide guidance on nutrition, puberty, contraception, delaying marriage and childbearing, abortion, substance misuse, and mental health problems.
*   **Outreach Activities:** Conducted in schools, colleges, teen clubs, and vocational training centres to provide information in spaces where adolescents congregate.

**B. Weekly Iron and Folic Acid Supplementation (WIFS)**
Aimed at meeting the challenge of high anemia prevalence and breaking the intergenerational cycle of anemia.
*   **Dosage:** Supervised weekly administration of **100 mg elemental iron and 500 µg folic acid** (Blue coloured tablet).
*   **De-worming:** Biannual administration of **Albendazole 400 mg** (six months apart).
*   **Screening:** Identifying moderate/severe anemia for appropriate health facility referral.

**C. Menstrual Hygiene Scheme (MHS)**
Targeted at adolescent girls (10-19 years) primarily in rural areas.
*   Community-based health education to promote menstrual health.
*   Ensuring access to high-quality, safe, and affordable sanitary napkins.
*   Ensuring safe disposal mechanisms for sanitary napkins.

**D. Rashtriya Kishor Swasthya Karyakram (RKSK)**
Launched in 2014, RKSK comprehensively addresses adolescent health beyond just reproductive and sexual health, utilizing a community-based peer-led (*"Saathiya"*) approach.
*   **<u>6 Strategic Priorities:</u>** Nutrition, Sexual & Reproductive Health (SRH), Non-communicable diseases (NCDs), Substance misuse, Injuries & violence (including gender-based violence), and Mental health.
*   **<u>7 Critical Components (7 C's):</u>** Coverage, Content, Communities, Clinics, Counselling, Communication, and Convergence.

---

### **Mnemonics to Remember**

**1. To remember the 5 Core Adolescent Interventions in RMNCH+A:**
**"T-P-A-I-M"** ➔ ***T***eens ***P***lay ***A***round ***I***n ***M***ud!
*   ***T***eenage pregnancy addressed
*   ***P***eer educators (community-based services)
*   ***A***RSH clinics strengthened
*   ***I***FA supplementation (Weekly)
*   ***M***enstrual hygiene promoted

**2. To remember the 7 C's of RKSK:**
***C***ute ***C***ats ***C***an ***C***limb ***C***ouches ***C***arefully ***C***onstantly
*   ***C***overage
*   ***C***ontent
*   ***C***ommunities
*   ***C***linics
*   ***C***ounselling
*   ***C***ommunication
*   ***C***onvergence

---

### **Clinical Relevance**
Adolescents (10-19 years) constitute over 21% of India's population. Early marriage and teenage pregnancy significantly increase the risk of maternal and infant mortality, low birth weight, and obstructed labor. By proactively addressing adolescent nutrition (anemia) and sexual health, the RMNCH+A strategy breaks the vicious cycle of intergenerational malnutrition and high maternal mortality, laying the foundation for a healthy adulthood and safer subsequent pregnancies.

> [!warning] Diagram Alert
> Flowchart illustrating the 'Continuum of Care' across the life cycle highlighting the transition stages from Adolescence/Pre-pregnancy ➔ Pregnancy ➔ Birth ➔ Newborn ➔ Childhood, detailing specific interventions at each stage within the health system.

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
