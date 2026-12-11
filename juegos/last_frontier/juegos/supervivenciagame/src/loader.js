export class Loader {


    constructor(){

        this.resources = {};

    }


    add(name,path){

        this.resources[name]=path;

    }


    get(name){

        return this.resources[name];

    }

}