public class IciciBankAdapter implements BankApis {

    IciciBankApi iciciBankApi;
    public IciciBankAdapter(){
        this.iciciBankApi = new IciciBankApi();
    }

    @Override
    public void makeTransaction(String accountNo, int amount) {
        iciciBankApi.sendMoney(accountNo,amount);
    }

    @Override
    public int checkBalance(String accountNo) {
        return iciciBankApi.fetchBalance(accountNo);
    }
}