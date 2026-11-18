public class PhonePe {
    
    BankApis bankApis,bankApis2;
    public PhonePe(){
        //this.bankApis = new YesBankAdapter();
        this.bankApis2 = new IciciBankAdapter();
    }
    public void makeTransaction(String accountNo, int amount){
       // bankApis.makeTransaction(accountNo,amount);
        bankApis2.makeTransaction(accountNo,amount);
    }

    public int checkBalance(String accountNO){
       // return bankApis.checkBalance(accountNO);
        return bankApis2.checkBalance(accountNO);
    }
}
